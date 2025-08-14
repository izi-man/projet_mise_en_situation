import sys
from pathlib import Path
from src.interface import InterfaceAnalyse

def configurer_application():
    """Configure l'environnement d'exécution"""
    racine_projet = Path(__file__).parent.parent
    sys.path.append(str(racine_projet))

    # Vérifie les dépendances
    try:
        import yaml
        import PyPDF2
    except ImportError as e:
        print(f"Erreur : dépendance manquante - {str(e)}")
        sys.exit(1)

def demarrer_interface():
    """Lance l'interface graphique principale"""
    app = InterfaceAnalyse()
    app.mainloop()

if __name__ == "__main__":
    configurer_application()
    demarrer_interface()