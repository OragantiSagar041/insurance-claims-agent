
import argparse
import sys
import os
import json
import logging
from dotenv import load_dotenv
from src.extractor import PDFExtractor
from src.llm_processor import LLMProcessor
from src.rules_engine import RulesEngine

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser(description="AI Insurance Claim Processing Agent")
    parser.add_argument("--input", default=None, help="Path to input PDF file")
    args = parser.parse_args()

    input_path = args.input
    
    # If no input provided, look for default in data/input
    if not input_path:
        default_dir = os.path.join("data", "input")
        files = [f for f in os.listdir(default_dir) if f.endswith(".pdf")]
        if files:
            input_path = os.path.join(default_dir, files[0])
            logger.info(f"No input file specified. Using found file: {input_path}")
        else:
            logger.error(f"No PDF files found in {default_dir}. Please specify --input or add a file.")
            sys.exit(1)

    if not os.path.exists(input_path):
        logger.error(f"Input file not found: {input_path}")
        sys.exit(1)

    logger.info(f"Processing claim: {input_path}")

    # Step 1: Extract Text
    extractor = PDFExtractor(input_path)
    raw_text = extractor.extract_text()
    
    if not raw_text:
        logger.error("Failed to extract text from PDF.")
        sys.exit(1)
        
    logger.info("Text extraction complete.")

    # Step 2: LLM Extraction
    processor = LLMProcessor()
    extracted_data = processor.extract_fields(raw_text)
    
    if not extracted_data:
        logger.error("Failed to extract structured data via LLM.")
        sys.exit(1)

    logger.info("LLM extraction complete.")

    # Step 3: Apply Rules
    engine = RulesEngine(extracted_data)
    result = engine.process_rules()
    
    logger.info(f"Formatting decision: {result['recommendedRoute']}")

    # Step 4: Output JSON
    output_dir = os.path.join("data", "output")
    os.makedirs(output_dir, exist_ok=True)
    
    filename = os.path.basename(input_path).replace(".pdf", "_result.json")
    output_path = os.path.join(output_dir, filename)
    
    with open(output_path, "w") as f:
        json.dump(result, f, indent=4)
        
    logger.info(f"Result saved to: {output_path}")
    print("\n--- FINAL OUTPUT ---")
    print(json.dumps(result, indent=4))

if __name__ == "__main__":
    main()
