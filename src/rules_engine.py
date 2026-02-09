
import logging
from typing import Dict, List, Any

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# List of mandatory fields based on the assessment
MANDATORY_FIELDS = [
    "policy_number",
    "insured_name",
    "effective_date",
    "date_of_loss",
    "description",
    "estimated_damage_amount"
]

FRAUD_KEYWORDS = ["fraud", "staged", "suspicious", "inconsistent", "fake"]

INJURY_KEYWORDS = ["injury", "pain", "hospital", "medical", "ambulance", "doctor", "er"]

class RulesEngine:
    """
    Applies business logic to determine claim routing.
    """
    def __init__(self, extracted_data: Dict[str, Any]):
        self.data = extracted_data
        self.missing_fields = []
        self.recommended_route = "Manual Review" # Default
        self.reasoning = ""

    def process_rules(self) -> Dict[str, Any]:
        """
        Executes the rule chain and returns the final decision object.
        """
        # Step 1: Check Missing Fields
        self._check_missing_fields()
        
        # Step 2: Determine Routing
        self._determine_route()
        
        return {
            "extractedFields": self.data,
            "missingFields": self.missing_fields,
            "recommendedRoute": self.recommended_route,
            "reasoning": self.reasoning
        }

    def _check_missing_fields(self):
        """
        Identifies any missing mandatory fields.
        """
        for field in MANDATORY_FIELDS:
            value = self.data.get(field)
            if value is None or (isinstance(value, str) and not value.strip()) or (isinstance(value, (int, float)) and value == 0):
                self.missing_fields.append(field)

    def _determine_route(self):
        """
        Applies hierarchy of rules to determine the route.
        """
        description = str(self.data.get("description", "")).lower()
        claim_type = str(self.data.get("claim_type", "")).lower()
        damage_amount = self.data.get("estimated_damage_amount", 0)
        
        # Convert damage to float safely
        try:
            damage_val = float(str(damage_amount).replace('$','').replace(',','')) if damage_amount else 0.0
        except ValueError:
            damage_val = 0.0

        # RULE 3: Fraud check (Top Priority)
        if any(keyword in description for keyword in FRAUD_KEYWORDS):
            self.recommended_route = "Investigation"
            self.reasoning = "Potential fraud indicators found in description."
            return

        # RULE 4: Injury check (High Priority)
        # Check for injury keywords BUT ignore if they are negated (e.g. "no injuries")
        # Simple negation check: if "no " appears before "injury" or similar phrases
        
        is_injury_claim = "injury" in claim_type
        
        # Check description for positive injury mentions
        found_injury_keyword = False
        for keyword in INJURY_KEYWORDS:
            if keyword in description:
                # Check context for negation
                # This is a basic check.
                if f"no {keyword}" not in description and f"no reported {keyword}" not in description:
                   found_injury_keyword = True
                   break
        
        # Explicit override for "no injuries" common phrase
        if "no injuries" in description or "no injury" in description:
            found_injury_keyword = False

        if is_injury_claim or found_injury_keyword:
            self.recommended_route = "Specialist Queue"
            self.reasoning = "Claim involves bodily injury."
            return

        # RULE 2: Missing Fields check
        if self.missing_fields:
            self.recommended_route = "Manual Review"
            self.reasoning = f"Essential fields missing: {', '.join(self.missing_fields)}"
            return

        # RULE 1: Value check
        # "If damage < 25,000 -> Fast Track"
        if damage_val > 0 and damage_val < 25000:
            self.recommended_route = "Fast Track"
            self.reasoning = f"Damage amount (${damage_val}) is under $25,000 and all fields are present."
            return
        
        # Default fallback
        self.recommended_route = "Manual Review"
        self.reasoning = "Damage amount exceeds threshold or standard processing req."
