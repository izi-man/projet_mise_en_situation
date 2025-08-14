# src/main.py
from extractor import TextExtractor
from analyzer import ContentAnalyzer
from alert_manager import AlertManager
import os

def process_file(file_path: str):
    print(f"\nAnalyse du fichier : {os.path.basename(file_path)}")
    
    # Extraction du texte
    try:
        text = TextExtractor.from_pdf(file_path)
        if not text.strip():
            print("⚠️ Aucun texte extrait (PDF scanné ou vide ?)")
            return []
    except Exception as e:
        print(f"❌ Erreur lors de l'extraction : {e}")
        return []

    # Analyse des données sensibles
    analyzer = ContentAnalyzer()
    findings = analyzer.analyze(text)
    
    # Affichage des résultats
    for item in findings:
        print(f"[{item['severity']}] {item['type']} : {item['value']}")
    
    # Alerte pour les éléments critiques
    if any(f['severity'] == "CRITIQUE" for f in findings):
        AlertManager().send_email(findings)
    
    return findings

if __name__ == "__main__":
    target_dir = r"C:\Users\User\Downloads\dossier"
    
    # Vérification de l'existence du dossier
    if not os.path.exists(target_dir):
        print(f"Erreur : Le dossier {target_dir} n'existe pas")
        exit()

    # Analyse de tous les PDFs
    for filename in os.listdir(target_dir):
        if filename.lower().endswith('.pdf'):
            file_path = os.path.join(target_dir, filename)
            process_file(file_path)