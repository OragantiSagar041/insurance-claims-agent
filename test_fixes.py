
import json
from src.llm_processor import LLMProcessor
from src.rules_engine import RulesEngine

def test_fixes():
    print("--- Testing Fixes ---")
    
    # 1. Setup Mock User Input (Simulating the 'bad' LLM response)
    # The LLMProcessor mock is already updated to return this problematic data:
    # "description": "Rear-ended at a stop light. No injuries reported."
    # "estimated_damage_amount": "$1,200.00" (String!)
    
    processor = LLMProcessor() # No API key -> Uses Mock
    data = processor.extract_fields("dummy text")
    
    print("\n[Checked] JSON Sanitizer:")
    damage = data.get("estimated_damage_amount")
    print(f"Raw Damage in Mock: '$1,200.00'")
    print(f"Sanitized Damage:   {damage} (Type: {type(damage).__name__})")
    
    if isinstance(damage, float) and damage == 1200.0:
        print("✅ PASS: Damage amount successfully converted to float.")
    else:
        print("❌ FAIL: Damage amount is not a float.")

    # 2. Test Routing Logic
    print("\n[Checked] Routing Logic:")
    engine = RulesEngine(data)
    result = engine.process_rules()
    
    route = result["recommendedRoute"]
    reason = result["reasoning"]
    
    print(f"Description: '{data['description']}'")
    print(f"Route:       {route}")
    print(f"Reasoning:   {reason}")
    
    if route == "Fast Track":
        print("✅ PASS: Correctly routed to Fast Track (Ignored 'No injuries').")
    else:
        print(f"❌ FAIL: Wrong route selected. Expected 'Fast Track'.")

if __name__ == "__main__":
    test_fixes()
