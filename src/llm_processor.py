
import os
import json
import logging
from typing import Dict, Any, Optional
from groq import Groq
from pydantic import BaseModel

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LLMProcessor:
    def __init__(self, api_key: str = None, model: str = "llama-3.3-70b-versatile"):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            logger.warning("No GROQ API Key found. Extraction will fail unless mocked.")
            self.client = None
        else:
            self.client = Groq(api_key=self.api_key)
        self.model = model

    def _sanitize_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Cleans and normalizes extracted data fields.
        """
        # Sanitize estimated_damage_amount to ensure it's a float
        damage = data.get("estimated_damage_amount")
        if damage is not None:
            try:
                # Convert to string first, remove common currency chars, then float
                damage_str = str(damage).replace("$", "").replace(",", "").strip()
                data["estimated_damage_amount"] = float(damage_str)
            except ValueError:
                data["estimated_damage_amount"] = None # Set to None if conversion fails
        return data

    def extract_fields(self, raw_text: str) -> Dict[str, Any]:
        """
        Sends raw text to the LLM and requests specifically formatted JSON.
        Returns a dictionary of the extracted fields.
        """
        if not self.client:
            # Mock response for testing without API key
            logger.info("Providing mock extract response due to missing API key.")
            mock_data = {
                "policy_number": "P123456789", 
                "insured_name": "John Doe", 
                "effective_date": "2023-01-01", 
                "expiration_date": "2024-01-01",
                "date_of_loss": "2023-06-15", 
                "time_of_loss": "14:30", 
                "location": "Main St & 5th Ave", 
                "description": "Rear-ended at a stop light. No injuries reported.", 
                "vehicle_year": "2019", 
                "vehicle_make": "Toyota", 
                "vehicle_model": "Camry", 
                "vin": "VIN1234567890", 
                "estimated_damage_amount": "$1,200.00", 
                "claim_type": "Collision", 
                "attachments": "Photos", 
                "initial_estimate": "$1,200.00"
            }
            return self._sanitize_data(mock_data)

        prompt = f"""
        You are an insurance claims processing expert. Extract the following fields from the provided ACORD Loss Notice text.
        Return strictly valid JSON format. Do not include markdown formatting (like ```json).
        If a field is not found, return null or an empty string.
        
        Fields to extract:
        - policy_number
        - insured_name (Policyholder name)
        - effective_date (Policy Effective Date)
        - expiration_date (Policy Expiration Date)
        - date_of_loss
        - time_of_loss
        - location (of accident/loss)
        - description (Description of Accident)
        - vehicle_year
        - vehicle_make
        - vehicle_model
        - vin (Vehicle Identification Number)
        - estimated_damage_amount (Numeric value, e.g. 2500.00. Extract from "Estimate Amount" or similar)
        - claim_type (Classify the claim based on description/type, e.g. "Collision", "Comprehensive", "Injury", "Theft")
        - attachments (List any attached docs if mentioned)
        - initial_estimate (The raw string for estimate if amount is tricky)

        Input Text:
        {raw_text}
        """

        try:
            logging.info("Sending request to Groq...")
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You extract structured insurance data. Return ONLY JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0,
                response_format={"type": "json_object"}
            )
            
            content = completion.choices[0].message.content
            
            data = json.loads(content.strip())
            
            return self._sanitize_data(data)
            
        except Exception as e:
            logger.error(f"LLM Extraction failed: {e}")
            return {}
