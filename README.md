# 🚗 SIGIR : Système Intelligent de Gestion des Infractions Routières

[![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue)]()
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://votre-lien-streamlit-si-deploye.com)
[![Dataset Kaggle](https://img.shields.io/badge/Dataset-Kaggle-blue?logo=kaggle)](https://www.kaggle.com/datasets/andrewmvd/car-plate-detection/data?select=annotations)


SIGIR est une solution logicielle "end-to-end" capable de transformer une capture visuelle de véhicule en un avis de contravention officiel. Ce projet combine Vision par Ordinateur, Data Engineering et Automatisation Administrative pour optimiser les processus de contrôle routier.

## ✨ Démonstration Vidéo / Captures d'écran

Visualisez le système en action :

### Interface Principale : Analyse et Détection
L'utilisateur sélectionne une image, observe le découpage de la plaque et lance l'OCR, puis valide le résultat.
![Interface de Détection](screenshots/analyse_1.png)

### Prévisualisation et Génération de Facture
Après validation, une facture PDF est générée instantanément et affichée dans l'interface, prête pour le téléchargement.
![Génération de Facture](screenshots/analyse_3.png)

### Tableau de Bord Statistique
Un aperçu des performances du système et de la répartition des infractions.
![Statistiques](screenshots/analyse_5.png)
---

## 🌟 Points Forts du Projet

- **Précision Accrue :** Prétraitement d'image avancé (CLAHE, Adaptive Thresholding, débruitage bilatéral) et analyse sur zone d'intérêt (ROI) pour maximiser la fiabilité de l'OCR.
- **Vitesse Optimisée :** Temps de traitement OCR réduit, avec des métriques d'exécution affichées en temps réel.
- **Interface Métier Intuitive :** Dashboard complet sous Streamlit, permettant une validation humaine aisée et une interaction fluide avec les données.
- **Architecture Modulaire :** Conception du code favorisant la maintenance et l'évolutivité avec une séparation claire des responsabilités (IA, données, UI).
- **Automatisation Administrative :** Génération instantanée et personnalisée d'avis de contravention au format PDF.
- **Gestion de Données :** Système léger de gestion des véhicules et propriétaires via fichiers CSV.

## 🛠️ Stack Technique

- **Langage de Programmation :** Python 3.10+
- **Vision par Ordinateur (CV) :** `OpenCV` pour le traitement d'image, `EasyOCR` pour la reconnaissance de texte.
- **Interface Utilisateur (UI) :** `Streamlit` pour le développement rapide d'applications web interactives.
- **Analyse et Manipulation de Données :** `Pandas` pour la gestion des DataFrames (CSV).
- **Génération de Documents :** `FPDF2` pour la création de fichiers PDF.
- **Utilitaires :** `Pillow` (PIL) pour la manipulation d'images, `NumPy` pour les opérations numériques.

## 📐 Architecture du Système

Le système est organisé en plusieurs modules, chacun ayant une responsabilité distincte :

1.  **Ingestion & Sélection (`main_app.py`) :** Charge des images et annotations XML à partir d'un répertoire local, permettant à l'utilisateur de choisir un cas d'étude.
2.  **Traitement d'Image & OCR (`lire_plaque.py`) :** Prétraite l'image pour isoler et optimiser la plaque d'immatriculation, puis applique l'OCR pour extraire le texte.
3.  **Validation & Rapprochement (`main_app.py`, `systeme_amendes.py`) :** L'utilisateur valide ou corrige l'immatriculation. Le système recherche ensuite le véhicule et son propriétaire dans les bases de données CSV.
4.  **Génération Administrative (`systeme_amendes.py`) :** Création d'un avis de contravention au format PDF avec les informations pertinentes.
5.  **Visualisation & Statistiques (`main_app.py`) :** Affiche un aperçu du PDF généré et présente des métriques clés de performance du système.

## 🚀 Installation et Lancement

Pour déployer et exécuter le projet localement, suivez ces étapes :

1.  **Cloner le dépôt GitHub :**
    ```bash
    git clone [https://github.com/TatangF/sigir-projet.git](https://github.com/ton-pseudo/sigir-projet.git)
    cd sigir-projet
    ```
2.  **Créer un environnement virtuel (recommandé) :**
    ```bash
    python -m venv venv
    # Sur Windows
    .\venv\Scripts\activate
    # Sur macOS/Linux
    source venv/bin/activate
    ```
3.  **Installer les dépendances requises :**
    ```bash
    pip install -r requirements.txt
    # Ou manuellement :
    # pip install streamlit opencv-python easyocr pandas fpdf2 pillow numpy
    ```
    *Note : Un fichier `requirements.txt` peut être généré via `pip freeze > requirements.txt` pour lister toutes les dépendances.*
4.  **Assurer la présence du Dataset :**
    Vérifiez que vos dossiers `car_plate_dataset/images` et `car_plate_dataset/annotations` sont correctement configurés et contiennent les images (`.png`, `.jpg`, `.jpeg`) et leurs fichiers d'annotation (`.xml`) correspondants. Modifiez les chemins `IMAGES_DIR` et `XML_DIR` dans `main_app.py` si nécessaire.
5.  **Lancer l'application Streamlit :**
    ```bash
    streamlit run main_app.py
    ```
    L'application s'ouvrira automatiquement dans votre navigateur web.

## 📈 Évolutions Futures

Ce projet offre de nombreuses pistes d'amélioration :

-   **[ ] Détection Complète par IA :** Intégration de modèles de détection d'objets (ex: YOLOv8) pour détecter et recadrer automatiquement la plaque d'immatriculation, éliminant ainsi le besoin de fichiers XML manuels.
-   **[ ] Traitement Vidéo en Temps Réel :** Adaptation du système pour analyser des flux vidéo en direct (caméras embarquées, surveillance) et détecter les infractions en continu.
-   **[ ] Base de Données Persistante :** Migration des fichiers CSV vers une base de données relationnelle robuste (ex: PostgreSQL) avec SQLAlchemy pour une gestion plus performante et sécurisée des données.
-   **[ ] Intégration Cloud :** Déploiement de l'application sur une plateforme Cloud (AWS, Azure, GCP) et utilisation de services de stockage objets (S3) pour les images.
-   **[ ] Envoi Automatique d'E-mails :** Ajout d'une fonctionnalité pour envoyer les avis de contravention par e-mail aux propriétaires concernés, en utilisant leurs adresses e-mail stockées.
-   **[ ] Gestion des Utilisateurs :** Implémentation d'un système d'authentification et de gestion des rôles pour les agents de contrôle.

---
*Projet développé pour illustrer l'intégration de l'intelligence artificielle dans les processus administratifs modernes.*
