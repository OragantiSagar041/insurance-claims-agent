
import pdfplumber
import logging
from typing import Optional

# Setup basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class PDFExtractor:
    """
    Handles PDF ingestion and text extraction.
    """
    def __init__(self, file_path: str):
        self.file_path = file_path

    def extract_text(self) -> Optional[str]:
        """
        Extracts all text from the PDF file.
        Returns the combined text or None if extraction fails.
        """
        try:
            with pdfplumber.open(self.file_path) as pdf:
                full_text = ""
                for page in pdf.pages:
                    text = page.extract_text()
                    if text:
                        full_text += text + "\n"
                
                if not full_text.strip():
                    logger.warning(f"No text extracted from {self.file_path}")
                    return None
                    
                return full_text
        except Exception as e:
            logger.error(f"Error reading PDF {self.file_path}: {e}")
            return None
