
import logging
from typing import Optional
import os

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def generate_dummy_pdf(output_path: str):
    """
    Generates a simple dummy PDF simulating an ACORD automobile loss notice.
    Useful for testing when no real PDF is available.
    """
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas
    except ImportError:
        logger.error("reportlab library not found. Please install dependencies.")
        return

    c = canvas.Canvas(output_path, pagesize=letter)
    
    # Simulate a structured form layout
    y = 750
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "ACORD AUTOMOBILE LOSS NOTICE")
    y -= 30
    
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "DATE: 2023-10-25")
    c.drawString(300, y, "AGENCY: SafeGuard Insurance")
    y -= 30
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(50, y, "POLICY INFORMATION")
    y -= 20
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "POLICY NUMBER: ANT-987654321")
    c.drawString(300, y, "EFFECTIVE DATE: 2023-01-01")
    y -= 20
    c.drawString(50, y, "INSURED NAME: Jane Smith")
    c.drawString(300, y, "EXPIRATION DATE: 2024-01-01")
    y -= 40
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(50, y, "LOSS INFORMATION")
    y -= 20
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "DATE OF LOSS: 2023-10-24")
    c.drawString(200, y, "TIME: 08:30 AM")
    y -= 20
    c.drawString(50, y, "LOCATION: Highway 101, Exit 42, San Francisco, CA")
    y -= 20
    c.drawString(50, y, "KIND OF LOSS: Collision")
    y -= 30
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(50, y, "DESCRIPTION OF ACCIDENT")
    y -= 20
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "Insured vehicle was rear-ended by another car while stopped in traffic.")
    y -= 15
    c.drawString(50, y, "Driver of other car admitted fault. No injuries reported.")
    y -= 40
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(50, y, "VEHICLE INFO")
    y -= 20
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "YEAR: 2020  MAKE: Honda  MODEL: Civic")
    y -= 20
    c.drawString(50, y, "VIN: 1HG...5678")
    y -= 40
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(50, y, "REMARKS")
    y -= 20
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "ESTIMATE AMOUNT: $1,200.00")
    c.drawString(300, y, "INITIAL EST: $1,200.00")
    
    c.save()
    logger.info(f"Generated dummy PDF at {output_path}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        generate_dummy_pdf(sys.argv[1])
    else:
        print("Usage: python src/utils.py <output_path>")
