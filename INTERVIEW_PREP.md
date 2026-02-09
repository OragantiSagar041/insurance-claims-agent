
# 🎤 Synapx AI Engineer Interview Prep

**Role:** AI Engineer / Agentic Workflow Specialist
**Company:** Synapx

Use this guide to explain your project confidently in an interview.

## 1. Project Overview (The "Elevator Pitch")
"I built an intelligent insurance claim processing agent that automates the ingestion, extraction, and routing of claim documents. It uses **Python** for the backend logic, **Groq (Llama 3)** for high-speed LLM text extraction, and a custom **Rules Engine** to determine if a claim should be fast-tracked or flagged for investigation."

## 2. Key Technical Components

### A. PDF Extraction (`pdfplumber`)
- **What it does:** Converts the raw PDF (ACORD form) into plain text.
- **Why:** `pdfplumber` is reliable for text-based PDFs and preserves layout better than older OCR tools for digital forms.

### B. LLM Extraction (`Groq` + `Pydantic`)
- **What it does:** Sends the raw noisy text to an LLM (Llama 3 via Groq) to extract structured JSON.
- **Why Groq?** It offers extremely low latency (fast inference), which is critical for real-time agentic workflows.
- **Prompt Engineering:** I used a system prompt that enforces strict JSON output and defines exactly which fields (Policy #, Date of Loss, Description) to extract.
- **Data Sanitization:** I implemented a cleaning layer to ensure fields like `estimated_damage_amount` are converted to pure floats, removing currency symbols ($) to prevent downstream errors.

### C. Logic & Routing (`Rules Engine`)
- **What it does:** Validates the extracted data and applies business rules.
- **Logic implemented:**
  - **Fast Track:** Claims under $25k with no missing info.
  - **Manual Review:** If fields are missing.
  - **Investigation:** If keywords like "fraud" or "staged" appear.
  - **Specialist:** If "injury" is detected (with negation handling to avoid false positives like "No injuries").
- **Why:** Large Language Models are probabilistic; for crucial business decisions, we need deterministic rules (code) on top of the probabilistic extraction (LLM).

## 3. Notable Challenges & Solutions

- **Challenge:** LLMs sometimes return markdown or extra text.
  - **Solution:** I implemented a cleaning step to strip ` ```json ` tags before parsing.
- **Challenge:** False Positives in Routing.
  - **Solution:** The LLM might flag "No injuries" as an injury claim. I added a rule check to explicitly ignore negations like "no injuries reported".
- **Challenge:** Floating point money values.
  - **Solution:** I implemented robust string cleaning (removing `$`, `,`) before converting to float for comparison.

## 4. Agentic AI Concepts (For Synapx)
- **Agent vs Script:** "This isn't just a script; it's an agent because it *perceives* input (PDF), *reasons* (LLM extraction), and *acts* (Routing decision). It can be extended to call external APIs (like a database lookup) autonomously."
- **Reliability:** "I combined probabilistic AI (LLM) with deterministic code (Rules Engine) to ensure 100% compliance with business rules while leveraging the flexibility of AI."

## 5. Future Improvements
- "I would add a 'human-in-the-loop' UI (like Streamlit) where agents can verify the 'Manual Review' pile."
- "I would implement a vector database (RAG) to check past claims for duplicate/fraud patterns."
