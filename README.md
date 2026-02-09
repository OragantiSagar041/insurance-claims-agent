
# 🛡️ AI Insurance Claim Processing Agent

> **An intelligent agentic workflow that reads ACORD insurance forms, extracts structured data using Llama 3 (via Groq), and autonomously routes claims based on business logic.**

---

## 📖 About The Project

This project demonstrates a production-ready **AI Agent** designed to automate the insurance claims intake process. Unlike simple scripts, this agent "reads" the document, understands context (checking for fraud or injuries), sanitizes the data, and makes a business decision on where to route the claim.

### 🧠 Core Features & Logic

1.  **Text Extraction**: Uses `pdfplumber` to extract high-fidelity text from PDF forms.
2.  **AI Reasoning (Groq Llama 3)**:
    *   Extracts 15+ fields including Policy Number, Date of Loss, and Description.
    *   **Smart Sanitization**: Automatically cleans messy dollar amounts (e.g., converts `"$1,200.00"` to `1200.0` float) to ensure valid JSON output.
3.  **Deterministic Rules Engine**:
    *   **Fast Track**: If damage is < $25,000 and all fields are present.
    *   **Specialist Queue**: If "injury" is detected. *Includes negation handling* (e.g., understands that "No injuries reported" is **NOT** an injury claim).
    *   **Investigation**: If suspicious keywords ("fraud", "staged") are found.
    *   **Manual Review**: If essential fields are missing.
4.  **Structured Output**: Delivers a strictly formatted JSON file ready for downstream API consumption.

---

## 🚀 How to Run

### Option 1: The Easy Way (Windows)
Simply double-click the **`run_agent.bat`** file. It will:
1.  Set up the Python environment.
2.  Install all dependencies.
3.  Generate a sample PDF.
4.  Run the agent.

### Option 2: Manual Setup

1.  **Clone & Install**:
    ```bash
    # Create virtual env
    python -m venv venv
    venv\Scripts\activate
    
    # Install dependencies
    pip install -r requirements.txt
    ```

2.  **Configure API Key**:
    *   Create a `.env` file in the root folder.
    *   Add your Groq API Key: `GROQ_API_KEY=gsk_...`
    *   *Note: If no key is provided, the agent runs in "Mock Mode" for testing.*

3.  **Run the Agent**:
    ```bash
    # Run with default sample
    python main.py --input "data/input/sample_claim.pdf"
    ```

---

## 📊 Output Explained

The agent generates a JSON file in `data/output/`. Here is an example of what it looks like:

```json
{
    "extractedFields": {
        "policy_number": "ANT-987654321",
        "description": "Rear-ended at a stop light. No injuries reported.",
        "estimated_damage_amount": 1200.0,
        "claim_type": "Collision"
    },
    "missingFields": [],
    "recommendedRoute": "Fast Track",
    "reasoning": "Damage amount ($1200.0) is under $25,000 and all fields are present."
}
```

### Why this result?
*   **Routing**: It selected **Fast Track** because the damage ($1,200) is under the $25k limit.
*   **Intelligence**: Even though the description contained the word "injuries", the **Rules Engine** correctly identified the phrase "No injuries reported" and acted accordingly, avoiding a false positive for the Specialist Queue.

---

## 📂 Project Structure

```text
/
├── main.py                 # 🎮 Orchestrator: Main entry point
├── run_agent.bat           # ⚡ One-click runner script
├── requirements.txt        # 📦 Dependencies (Groq, PDFPlumber, etc.)
├── .env                    # 🔑 API Keys (GitIgnored)
├── src/
│   ├── extractor.py        # 📄 PDF Reading Logic
│   ├── llm_processor.py    # 🤖 AI Extraction & Data Sanitization
│   ├── rules_engine.py     # ⚖️ Business Logic & Routing Rules
│   └── utils.py            # 🛠️ Helper to generate dummy PDFs
└── data/
    ├── input/              # 📥 Drop your PDFs here
    └── output/             # 📤 JSON results appear here
```

---
**Author**: AI Engineer
**Tech Stack**: Python, Groq (Llama 3), Pydantic, PDFPlumber
