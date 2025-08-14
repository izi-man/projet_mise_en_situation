import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from src.extractor import TextExtractor
from src.analyseur import AnalyseurContenu
from src.alert_manager import GestionnaireAlertes

class InterfaceAnalyse(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Détecteur de Données Sensibles v2.0")
        self.geometry("1000x700")
        
        # Initialisation des composants
        self.extracteur = TextExtractor()
        self.analyseur = AnalyseurContenu()
        self.gestionnaire_alertes = GestionnaireAlertes()
        self.fichier_courant = None
        
        self._configurer_interface()
    
    def _configurer_interface(self):
        """Configure les éléments visuels"""
        cadre_principal = ttk.Frame(self, padding=20)
        cadre_principal.pack(expand=True, fill=tk.BOTH)
        
        # Contrôles supérieurs
        cadre_controles = ttk.Frame(cadre_principal)
        cadre_controles.pack(fill=tk.X, pady=10)
        
        ttk.Button(
            cadre_controles,
            text="Ouvrir Document",
            command=self._ouvrir_document
        ).pack(side=tk.LEFT, padx=5)
        
        #  résultats
        cadre_resultats = ttk.LabelFrame(
            cadre_principal,
            text="Résultats d'Analyse",
            padding=10
        )
        cadre_resultats.pack(expand=True, fill=tk.BOTH)
        
        # Tableau de résultats
        colonnes = ('type', 'valeur', 'criticite')
        self.tableau = ttk.Treeview(
            cadre_resultats,
            columns=colonnes,
            show='headings',
            selectmode='browse'
        )
        
        # Configuration des colonnes
        for col in colonnes:
            self.tableau.heading(col, text=col.capitalize())
            self.tableau.column(col, width=150 if col != 'valeur' else 400)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(
            cadre_resultats,
            orient=tk.VERTICAL,
            command=self.tableau.yview
        )
        self.tableau.configure(yscrollcommand=scrollbar.set)
        self.tableau.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.zone_contexte = tk.Text(
            cadre_resultats,
            height=5,
            wrap=tk.WORD,
            state=tk.DISABLED,
            background='#f8f8f8'
        )
        self.zone_contexte.pack(fill=tk.X, pady=(10, 0))
        
        # Événements
        self.tableau.bind('<<TreeviewSelect>>', self._afficher_contexte)
    
    def _ouvrir_document(self):
        """Ouvre et analyse un document"""
        types_fichiers = [
            ("Documents", "*.pdf *.docx *.txt"),
            ("PDF", "*.pdf"),
            ("Word", "*.docx"),
            ("Texte", "*.txt")
        ]
        
        chemin = filedialog.askopenfilename(filetypes=types_fichiers)
        if chemin:
            self.fichier_courant = Path(chemin)
            self._analyser_document()
    
    def _analyser_document(self):
        """Exécute l'analyse complète"""
        self.tableau.delete(*self.tableau.get_children())
        
        if not self.fichier_courant.exists():
            messagebox.showerror("Erreur", "Fichier introuvable")
            return
        
        # Extraction du texte
        extension = self.fichier_courant.suffix.lower()
        texte = ""
        
        if extension == '.pdf':
            texte = self.extracteur.from_pdf(self.fichier_courant)
        elif extension == '.docx':
            texte = self.extracteur.from_docx(self.fichier_courant)
        else:
            texte = self.extracteur.from_txt(self.fichier_courant)
        
        if not texte:
            messagebox.showwarning("Avertissement", "Aucun texte extrait")
            return
        
        # Analyse et affichage
        resultats = self.analyseur.analyser_texte(texte)
        for item in resultats:
            self.tableau.insert(
                '',
                tk.END,
                values=(item['type'], item['valeur'], item['criticite']),
                text=item['contexte']
            )
        
        # Alerte 
        if any(r['criticite'] == "CRITIQUE" for r in resultats):
            self.gestionnaire_alertes.envoyer_alerte(resultats)
    
    def _afficher_contexte(self, event):
        """Affiche le contexte de l'élément sélectionné"""
        selection = self.tableau.focus()
        if selection:
            contexte = self.tableau.item(selection, 'text')
            self.zone_contexte.config(state=tk.NORMAL)
            self.zone_contexte.delete(1.0, tk.END)
            self.zone_contexte.insert(tk.END, f"Contexte :\n{contexte}")
            self.zone_contexte.config(state=tk.DISABLED)

if __name__ == "__main__":
    app = InterfaceAnalyse()
    app.mainloop()