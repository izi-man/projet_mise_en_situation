import smtplib
import yaml
from typing import List, Dict

class AlertManager:
    def __init__(self, config_path: str = "../config/alert_config.yaml"):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

    def send_email(self, findings: List[Dict]):
        body = "⚠️ DONNÉES SENSIBLES DÉTECTÉES :\n"
        for item in findings:
            body += f"- {item['type']}: {item['value']} ({item['severity']})\n"

        try:
            with smtplib.SMTP(self.config['smtp_server'], self.config['smtp_port']) as server:
                server.starttls()
                server.login(self.config['email_user'], self.config['email_password'])
                server.sendmail(
                    from_addr=self.config['email_user'],
                    to_addrs=self.config['alert_emails'],
                    msg=body
                )
                print("Alerte email envoyée avec succès")
        except Exception as e:
            print(f"Erreur d'envoi email : {e}")