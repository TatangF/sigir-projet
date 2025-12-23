import streamlit as st
import cv2
import pandas as pd
import os
import time
import base64
from PIL import Image

# Import de vos fonctions
from lire_plaque import imread_utf8, lire_bbox, preprocess_plaque, corriger_plaque, lire_plaque
from systeme_amendes import initialiser_base_csv, creer_facture_pdf

# Configuration
st.set_page_config(page_title="Système d'Amendes IA", page_icon="🚗", layout="wide")

# Chemins
IMAGES_DIR = r"C:\Users\Férol\Documents\Projet_routier\car_plate_dataset\images"
XML_DIR = r"C:\Users\Férol\Documents\Projet_routier\car_plate_dataset\annotations"

initialiser_base_csv()

# Navigation
st.sidebar.title("🚔 Menu Principal")
page = st.sidebar.radio("Navigation", ["Analyse & Détection", "Base de données", "Statistiques"])

def get_base64_pdf(file_path):
    with open(file_path, "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode('utf-8')
    return f'<embed src="data:application/pdf;base64,{base64_pdf}" width="100%" height="500" type="application/pdf">'

# --- PAGE 1: ANALYSE & DÉTECTION ---
if page == "Analyse & Détection":
    st.title("🚗 Analyse et Correction OCR")
    
    if os.path.exists(IMAGES_DIR):
        files = [f for f in os.listdir(IMAGES_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        selected_file = st.sidebar.selectbox("Sélectionner un véhicule :", files)
    
    if selected_file:
        img_path = os.path.join(IMAGES_DIR, selected_file)
        xml_path = os.path.join(XML_DIR, os.path.splitext(selected_file)[0] + ".xml")

        col1, col2 = st.columns([1, 1])

        with col1:
            st.subheader("🖼️ Images du véhicule")
            full_img = Image.open(img_path)
            st.image(full_img, caption="Vue d'ensemble", use_container_width=True)
            
            # --- SECTION ZOOM (CROPPING) --- (CORRIGÉ)
            try:
                # Utilisation de imread_utf8 au lieu de cv2.imread pour gérer le "é" de Férol
                image_cv = imread_utf8(img_path) 
                
                if image_cv is not None:
                    xmin, ymin, xmax, ymax = lire_bbox(xml_path)
                    # Découpage de la plaque
                    roi = image_cv[ymin:ymax, xmin:xmax]
                    roi_rgb = cv2.cvtColor(roi, cv2.COLOR_BGR2RGB)
                    st.image(roi_rgb, caption="Zoom sur la plaque d'immatriculation", width=300)
                else:
                    st.error("L'image n'a pas pu être chargée pour le zoom.")
            except Exception as e:
                st.error(f"Erreur lors du zoom : {e}")

            # Bouton de lancement
            if st.button("🔍 Lancer la lecture OCR", type="primary"):
                start_time = time.time()
    
                with st.spinner("Analyse IA en cours..."):
                    # 1. Préparation de l'image (Zoom et Prétraitement)
                    image_cv = imread_utf8(img_path)
                    xmin, ymin, xmax, ymax = lire_bbox(xml_path)
                    roi = image_cv[ymin:ymax, xmin:xmax]
        
                    # 2. Affichage pour l'utilisateur
                    processed_roi = preprocess_plaque(roi)
                    st.image(processed_roi, caption="Vue IA (Image prétraitée)", width=300)
        
                    # 3. Lancement OCR UNIQUE
                    # On s'assure que lire_plaque utilise bien le ROI pour l'analyse
                    res_plaque, res_conf = lire_plaque(img_path, xml_path)
        
                    # 4. Enregistrement des résultats
                    st.session_state['plaque_detectee'] = res_plaque
                    st.session_state['confiance'] = res_conf
                    st.session_state['execution_time'] = time.time() - start_time
        
                    # Petit message de succès avec le temps
                    st.toast(f"Analyse terminée en {st.session_state['execution_time']:.2f}s", icon="✅")

        with col2:
            st.subheader("📝 Validation & Facturation")
            
            # On récupère la valeur détectée ou une chaîne vide
            valeur_initiale = st.session_state.get('plaque_detectee', "")
            
            with st.form("validation_form"):
                # LE CHAMP MODIFIABLE PRE-REMPLI
                plaque_a_valider = st.text_input("Immatriculation (corriger si besoin) :", value=valeur_initiale)
                
                df_t = pd.read_csv('amendes_tarifs.csv')
                infraction = st.selectbox("Type d'infraction :", df_t['type_infraction'].tolist())
                
                generer = st.form_submit_button("Générer la facture")

            if generer:
                df_v = pd.read_csv('vehicules.csv')
                df_p = pd.read_csv('proprietaires.csv')
                
                vehicule = df_v[df_v['plaque'] == plaque_a_valider]
                
                if not vehicule.empty:
                    id_p = vehicule.iloc[0]['id_proprio']
                    proprio = df_p[df_p['id_proprio'] == id_p].iloc[0]
                    tarif = df_t[df_t['type_infraction'] == infraction].iloc[0]

                    infos = {
                        'nom': proprio['nom'], 'adresse': proprio['adresse'],
                        'plaque': plaque_a_valider, 'marque': vehicule.iloc[0]['marque'],
                        'infraction': infraction, 'montant': tarif['montant']
                    }
                    
                    pdf_path = creer_facture_pdf(infos)
                    st.success(f"Analysé en {st.session_state.get('execution_time', 0):.2f}s")
                    
                    # Affichage direct du PDF
                    st.markdown("### Aperçu de la facture")
                    pdf_html = get_base64_pdf(pdf_path)
                    st.markdown(pdf_html, unsafe_allow_html=True)
                    
                    with open(pdf_path, "rb") as f:
                        st.download_button("📥 Télécharger pour impression", f, file_name=pdf_path)
                else:
                    st.error(f"La plaque '{plaque_a_valider}' est inconnue dans la base des véhicules.")

# --- PAGES STATS ET BASE (Identiques au précédent) ---
elif page == "Base de données":
    st.title("📊 Gestion du Fichier National")
    tab1, tab2 = st.tabs(["Véhicules", "Propriétaires"])
    
    with tab1:
        df_v = pd.read_csv('vehicules.csv')
        st.dataframe(df_v, use_container_width=True)
    
    with tab2:
        df_p = pd.read_csv('proprietaires.csv')
        st.dataframe(df_p, use_container_width=True)
elif page == "Statistiques":
    st.title("📈 Tableau de bord")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Temps d'exécution moyen", f"{st.session_state.get('execution_time', 0):.2f}s")
    st.bar_chart(pd.DataFrame({'Infractions': [10, 20, 15], 'Types': ['Vitesse', 'Feu', 'Stop']}).set_index('Types'))