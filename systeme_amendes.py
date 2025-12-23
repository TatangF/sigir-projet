import pandas as pd
import os
from fpdf import FPDF
from datetime import datetime

# ==========================================
# 1. INITIALISATION DES DONNÉES (MODULAIRE)
# ==========================================
def initialiser_base_csv():
    """Crée les fichiers CSV nécessaires s'ils n'existent pas."""
    if not os.path.exists('vehicules.csv'):
        # Table des Propriétaires
        data_p = {
            'id_proprio': [1, 2, 3, 4],
            'nom': ['Jean Dupont', 'Marie Curie', 'Lucas Bernard', 'Sophie Martin'],
            'adresse': ['12 Rue de la Paix, Paris', '5 Av. des Sciences, Lyon', '88 Bd de la Mer, Marseille', '3 Imp. des Fleurs, Bordeaux'],
            'email': ['jean@email.com', 'marie@email.com', 'lucas@email.com', 'sophie@email.com']
        }
        pd.DataFrame(data_p).to_csv('proprietaires.csv', index=False)

        # Table des Véhicules
        data_v = {
            'plaque': ['4PG0HN112', 'H2G0LX8', 'MH208220', 'C217K0D'],
            'marque': ['Suzuki', 'Tesla Model 3', 'Renault Clio', 'Volkswagen Golf'],
            'id_proprio': [1, 2, 3, 4]
        }
        pd.DataFrame(data_v).to_csv('vehicules.csv', index=False)

        # Table des Tarifs
        data_t = {
            'type_infraction': ['Excès de vitesse', 'Stationnement gênant', 'Feu rouge grillé', 'Téléphone au volant'],
            'montant': [135, 35, 135, 135]
        }
        pd.DataFrame(data_t).to_csv('amendes_tarifs.csv', index=False)
        print("✅ Fichiers CSV créés avec succès.")
    else:
        print("ℹ️ Les fichiers CSV existent déjà, passage à l'étape suivante.")

# ==========================================
# 2. GÉNÉRATION DE LA FACTURE PDF
# ==========================================
def creer_facture_pdf(infos):
    """Génère un fichier PDF à partir d'un dictionnaire d'informations."""
    pdf = FPDF()
    pdf.add_page()
    
    # Design de la facture
    pdf.set_font("Helvetica", 'B', 16)
    pdf.set_text_color(200, 0, 0)
    pdf.cell(190, 10, "AVIS DE CONTRAVENTION OFFICIEL", ln=True, align='C')
    
    pdf.ln(10)
    pdf.set_font("Helvetica", '', 12)
    pdf.set_text_color(0, 0, 0)
    
    # Bloc Destinataire
    pdf.cell(100, 8, f"Propriétaire : {infos['nom']}", ln=True)
    pdf.multi_cell(100, 8, f"Adresse : {infos['adresse']}")
    pdf.ln(10)
    
    # Tableau Détails
    pdf.set_fill_color(240, 240, 240)
    pdf.set_font("Helvetica", 'B', 12)
    pdf.cell(95, 10, "Détail du véhicule", 1, 0, 'C', True)
    pdf.cell(95, 10, "Détail de l'infraction", 1, 1, 'C', True)
    
    pdf.set_font("Helvetica", '', 11)
    pdf.cell(95, 10, f"Plaque : {infos['plaque']}", 1, 0)
    pdf.cell(95, 10, f"Type : {infos['infraction']}", 1, 1)
    pdf.cell(95, 10, f"Marque : {infos['marque']}", 1, 0)
    pdf.set_font("Helvetica", 'B', 11)
    pdf.cell(95, 10, f"MONTANT : {infos['montant']} EUR", 1, 1)
    
    nom_fichier = f"Facture_{infos['plaque']}.pdf"
    pdf.output(nom_fichier)
    return nom_fichier

# ==========================================
# 3. LOGIQUE PRINCIPALE (MAIN)
# ==========================================
def executer_processus(plaque_ocr, infraction_commise):
    initialiser_base_csv()
    
    # Charger les données
    df_v = pd.read_csv('vehicules.csv')
    df_p = pd.read_csv('proprietaires.csv')
    df_t = pd.read_csv('amendes_tarifs.csv')
    
    # Recherche
    vehicule = df_v[df_v['plaque'] == plaque_ocr]
    
    if not vehicule.empty:
        id_p = vehicule.iloc[0]['id_proprio']
        proprio = df_p[df_p['id_proprio'] == id_p].iloc[0]
        tarif = df_t[df_t['type_infraction'] == infraction_commise].iloc[0]
        
        # Préparer les données pour le PDF
        data_final = {
            'nom': proprio['nom'],
            'adresse': proprio['adresse'],
            'plaque': plaque_ocr,
            'marque': vehicule.iloc[0]['marque'],
            'infraction': infraction_commise,
            'montant': tarif['montant']
        }
        
        fichier = creer_facture_pdf(data_final)
        print(f"🚀 Succès ! Le fichier '{fichier}' a été généré pour {proprio['nom']}.")
    else:
        print(f"❌ La plaque {plaque_ocr} n'est pas enregistrée dans la base de données.")

# --- EXÉCUTION DU TEST ---
#if __name__ == "__main__":
    # Simulez ici le texte que votre OCR a trouvé
    #plaque_trouvee_par_ocr = "4PG0HN112" 
    #executer_processus(plaque_trouvee_par_ocr, "Excès de vitesse")