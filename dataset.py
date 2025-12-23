import os
import pandas as pd
from lire_plaque import lire_plaque


IMAGES_DIR = r"C:\Users\Férol\Documents\Projet_routier\car_plate_dataset\images"
XML_DIR = r"C:\Users\Férol\Documents\Projet_routier\car_plate_dataset\annotations"
OUTPUT_CSV = r"C:\Users\Férol\Documents\Projet_routier\resultats_plaques.csv"


def traiter_dataset(images_dir, xml_dir):
    """
    Parcourt toutes les images une seule fois
    et retourne la liste complète des résultats OCR.
    """
    resultats = []

    for file in os.listdir(images_dir):
        if file.lower().endswith((".png", ".jpg", ".jpeg")):
            image_path = os.path.join(images_dir, file)
            xml_path = os.path.join(xml_dir, os.path.splitext(file)[0] + ".xml")

            if not os.path.exists(xml_path):
                continue

            res = lire_plaque(image_path, xml_path)
            if res:
                resultats.append(res)

    return resultats


def sauvegarder_csv(resultats, output_path):
    """
    Écrit les résultats dans un CSV
    sans jamais relancer l’OCR.
    """
    df = pd.DataFrame(resultats)
    df.to_csv(output_path, index=False, encoding="utf-8")
    print(f"Fichier CSV généré : {output_path}")


if __name__ == "__main__":
    # 🔒 POINT D’ENTRÉE UNIQUE
    resultats = traiter_dataset(IMAGES_DIR, XML_DIR)
    sauvegarder_csv(resultats, OUTPUT_CSV)
