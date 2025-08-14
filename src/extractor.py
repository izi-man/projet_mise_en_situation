import PyPDF2
import docx
from pathlib import Path

class TextExtractor:
    @staticmethod
    def from_pdf(file_path: Path) -> str:
        """Extrait le texte d'un PDF"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                for page in reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Erreur PDF: {e}")
        return text.strip()

    @staticmethod
    def from_docx(file_path: Path) -> str:
        """Extrait le texte d'un document Word"""
        try:
            doc = docx.Document(file_path)
            return "\n".join(para.text for para in doc.paragraphs)
        except Exception as e:
            print(f"Erreur DOCX: {e}")
            return ""

    @staticmethod
    def from_txt(file_path: Path) -> str:
        """Lit un fichier texte"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Erreur TXT: {e}")
            return ""