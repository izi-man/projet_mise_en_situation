import smtplib
import yaml
from pathlib import Path
from typing import List, Dict

class GestionnaireAlertes:
    def __init__(self, config_path: Path = None):
        if not config_path:
            config_path = Path(__file__).parent.parent / "config" / "alert_config.yaml"
        
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                self.config = yaml.safe_load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Fichier de configuration introuvable : {config_path}")

    def envoyer_alerte(self, resultats: List[Dict]) -> bool:
        """Envoie une alerte par email pour les détections critiques"""
        elements_critiques = [r for r in resultats if r.get('criticite') == "CRITIQUE"]
        
        if not elements_critiques:
            return False

        corps = "⚠️ ALERTE - DONNÉES SENSIBLES DÉTECTÉES ⚠️\n\n"
        corps += "\n".join(
            f"- {item['type']}: {item['valeur']}\n  Contexte: {item.get('contexte', '')}"
            for item in elements_critiques
        )

        try:
            with smtplib.SMTP(
                host=self.config["email"]["serveur_smtp"],
                port=self.config["email"]["port_smtp"]
            ) as serveur:
                serveur.starttls()
                serveur.login(
                    self.config["email"]["utilisateur"],
                    self.config["email"]["mot_de_passe"]
                )
                serveur.sendmail(
                    from_addr=self.config["email"]["expediteur"],
                    to_addrs=self.config["email"]["destinataires"],
                    msg=corps.encode('utf-8')
                )
            return True
        except Exception as e:
            print(f"Échec d'envoi d'alerte : {str(e)}")
            return False