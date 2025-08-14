import re
import json
from pathlib import Path
from typing import List, Dict

class AnalyseurContenu:  
    def __init__(self, config_path: Path = None):
        if not config_path:
            config_path = Path(__file__).parent.parent / "config" / "patterns.json"
        
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                self.motifs = json.load(f)  
        except FileNotFoundError:
            raise FileNotFoundError(f"Fichier de configuration introuvable : {config_path}")

    def analyser_texte(self, texte: str) -> List[Dict]:  
        """Analyse le texte pour détecter des contenus sensibles"""
        resultats = []
        
        for etiquette, regle in self.motifs.items():
            if "pattern" in regle:
                for correspondance in re.finditer(regle["pattern"], texte):
                    resultats.append({
                        "type": etiquette,
                        "valeur": correspondance.group(),
                        "criticite": regle.get("severity", "MODÉRÉ"),  
                        "contexte": self._extraire_contexte(texte, correspondance.start(), correspondance.end())
                    })
        return resultats

    def _extraire_contexte(self, texte: str, debut: int, fin: int, taille=30) -> str:
        """Extrait le contexte autour d'une correspondance"""
        return texte[max(0, debut-taille):min(len(texte), fin+taille)]
        return results 