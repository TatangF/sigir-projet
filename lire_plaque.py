import cv2
import easyocr
import numpy as np
import xml.etree.ElementTree as ET
import os
import re

def imread_utf8(path):
    data = np.fromfile(path, dtype=np.uint8)
    return cv2.imdecode(data, cv2.IMREAD_COLOR)

def lire_bbox(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    bndbox = root.find(".//bndbox")

    return (
        int(bndbox.find("xmin").text),
        int(bndbox.find("ymin").text),
        int(bndbox.find("xmax").text),
        int(bndbox.find("ymax").text)
    )

def preprocess_plaque(roi):
    # 1. Conversion en gris
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

    # 2. Redimensionnement (Upscaling) 
    # Plus l'image est petite, plus l'OCR peine. On l'agrandit proprement.
    gray = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    # 3. Suppression du bruit tout en gardant les contours nets
    distilled = cv2.bilateralFilter(gray, 11, 17, 17)

    # 4. Augmentation du contraste (CLAHE)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    contrast = clahe.apply(distilled)

    # 5. Seuillage adaptatif pour obtenir du Noir et Blanc pur
    thresh = cv2.adaptiveThreshold(
        contrast, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
        cv2.THRESH_BINARY, 11, 2
    )

    return thresh

def corriger_plaque(texte):
    corrections = {
        'O': '0',
        'I': '1',
        'Z': '2',
        'S': '5',
        'B': '8'
    }
    return ''.join(corrections.get(c, c) for c in texte)


def lire_plaque(image_path, xml_path):
    if not os.path.exists(image_path) or not os.path.exists(xml_path):
        print("Image ou annotation introuvable.")
        return

    reader = easyocr.Reader(['en'], gpu=False, verbose=False)

    image = imread_utf8(image_path)
    if image is None:
        print("Erreur de lecture de l'image.")
        return

    xmin, ymin, xmax, ymax = lire_bbox(xml_path)

    h, w = image.shape[:2]
    xmin, ymin = max(0, xmin), max(0, ymin)
    xmax, ymax = min(w, xmax), min(h, ymax)

    roi = image[ymin:ymax, xmin:xmax]
    prep = preprocess_plaque(roi)

    results = reader.readtext(
        prep,
        allowlist="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
        detail=1,
        paragraph=False,
        contrast_ths=0.5,
        adjust_contrast=0.7,
        text_threshold=0.6,
        low_text=0.3,
        link_threshold=0.4
    )

    print("\n--- Résultat OCR ---")

    best = None
    for _, text, conf in results:
        text = text.replace(" ", "").upper()
        text = corriger_plaque(text)
        if re.match(r"^[A-Z0-9\-]{5,10}$", text):
            if best is None or conf > best[1]:
                best = (text, conf)

    # ... (fin de ta boucle de détection)
    if best:
        # Au lieu de print, on renvoie les valeurs au script qui a appelé la fonction
        return best[0], best[1] # Retourne le texte et la confiance
    else:
        # On renvoie des valeurs par défaut pour éviter que le programme ne plante
        return "NON DETECTEE", 0.0

# --- TEST ---
#lire_plaque(
#    r"C:\Users\Férol\Documents\Projet_routier\car_plate_dataset\images\Cars1.png",
#    r"C:\Users\Férol\Documents\Projet_routier\car_plate_dataset\annotations\Cars1.xml"
#)
