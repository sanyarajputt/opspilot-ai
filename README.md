OpsPilot AI

### An AI-powered merchant operations and transaction investigation platform

OpsPilot is a multi-stage AI system designed to automate merchant transaction reconciliation, investigate payment exceptions, and assist operational decision-making.

It combines deterministic reconciliation logic with LLM-powered investigation and retrieval-augmented generation (RAG) to identify discrepancies, retrieve relevant policies, generate structured root-cause analysis, and route cases based on confidence.

The core principle: Deterministic systems handle financial validation; AI handles contextual investigation and decision support.

#Key Capabilities

Transaction Reconciliation: Matches bank and payment gateway records to identify discrepancies.

Exception Detection: Identifies amount mismatches, date discrepancies and unmatched transactions.

Policy Retrieval: Uses RAG to retrieve relevant operational policies.

AI Investigation: Uses Gemini to analyse exceptions against transaction evidence and retrieved context.

Confidence-Based Routing: Supports automated resolution and human review.

Operational Dashboard: Provides visibility into reconciliation results and investigation outcomes.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![License](https://img.shields.io/badge/License-MIT-green)
##  Demo

 **Demo Video:** *https://youtu.be/0VRmgT-9Iw0*

 **GitHub:** https://github.com/sanyarajputt/opspilot-ai


 ## Engineering Decisions

| Component | Design Decision | Purpose |
|---|---|---|
| Reconciliation | Deterministic Python logic | Ensure predictable financial matching |
| LLM Investigation | Gemini 2.5 Flash | Interpret exceptions using contextual evidence |
| Retrieval | RAG pipeline | Ground investigations in relevant policies |
| Vector Database | ChromaDB | Store and retrieve policy embeddings |
| Validation | Pydantic | Enforce structured output validation |
| Orchestration | Python / LangGraph where implemented | Coordinate processing stages |
| Interface | Streamlit | Expose operational insights |

### Why Hybrid AI?

Financial reconciliation requires deterministic and auditable logic. LLMs are better suited to contextual interpretation than exact financial matching.

OpsPilot separates these responsibilities: conventional code identifies discrepancies, while the AI investigation layer helps explain them and recommend actions.

---
## Major Achievements

-  AI-assisted payment exception investigation
-  Automated transaction reconciliation
-  Explainable root cause analysis
-  Confidence scoring
-  Human-in-the-loop approval workflow
-  Interactive Streamlit dashboard

#  Features

### 🔍 Intelligent Reconciliation
- Compares Bank Statement vs Gateway Transactions
- Detects:
  -  Matched Transactions
  -  Amount Mismatches
  -  Date Mismatches
  -  Missing Bank Transactions
  -  Missing Gateway Transactions

###  AI Investigation Agent

For every detected exception, OpsPilot AI automatically:

- Generates a concise investigation summary
- Identifies probable root causes
- Suggests possible explanations
- Recommends next actions
- Assigns confidence scores

###  Human Review Dashboard

Operations teams can:

- Review AI findings
- Inspect transaction details
- Follow investigation timeline
- Approve / Reject / Override recommendations

---

#  System Architecture

```text
                         ┌─────────────────────┐
                         │   Bank Statement    │
                         │        CSV          │
                         └──────────┬──────────┘
                                    │
                                    │
                         ┌───────── ▼──────────┐
                         │   Gateway Logs      │
                         │        CSV          │
                         └──────────┬──────────┘
                                    │
                                    ▼
                    ┌─────────────────────────────┐
                    │   RECONCILIATION ENGINE     │
                    │                             │
                    │ • Match transaction IDs     │
                    │ • Compare amounts           │
                    │ • Compare dates             │
                    │ • Detect missing records    │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                         ┌──────────────────┐
                         │ EXCEPTION        │
                         │ DETECTION        │
                         └────────┬─────────┘
                                  │
                                  ▼
                     ┌──────────────────────────┐
                     │     RAG POLICY ENGINE    │
                     │                          │
                     │ Policy Documents         │
                     │        ↓                 │
                     │ Sentence Transformers    │
                     │        ↓                 │
                     │      ChromaDB            │
                     │        ↓                 │
                     │ Relevant Policy Chunks   │
                     └────────────┬─────────────┘
                                  │
                                  ▼
               ┌────────────────────────────────────┐
               │        AI INVESTIGATOR             │
               │          Gemini 2.5 Flash          │
               │                                    │
               │ Transaction Evidence               │
               │          +                         │
               │ Retrieved Policy Evidence          │
               │          ↓                         │
               │ Structured Investigation           │
               └────────────────┬───────────────────┘
                               │
                               ▼
              ┌────────────────────────────────────┐
              │      INVESTIGATION RESULT          │
              │                                    │
              │ • Summary                          │
              │ • Root Cause                       │
              │ • Possible Causes                  │
              │ • Recommendation                   │
              │ • Confidence                       │
              └────────────────┬───────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   DECISION ENGINE    │
                    │                      │
                    │ Confidence / Policy  │
                    │        ↓             │
                    │ Auto-resolve OR      │
                    │ Human Review         │
                    └──────────┬───────────┘
                               │
                    ┌──────────┴───────────┐
                    ▼                      ▼
             ┌──────────────┐       ┌───────────────┐
             │ AUTO-RESOLVE │       │ HUMAN REVIEW  │
             └──────────────┘       └───────┬───────┘
                                            │
                                            ▼
                                  ┌──────────────────┐
                                  │  STREAMLIT UI    │
                                  │                  │
                                  │ Dashboard        │
                                  │ Exception Queue  │
                                  │ Investigation    │
                                  │ Timeline         │
                                  │ Decision         │
                                  └──────────────────┘
```

---

#  Workflow

```text
                    OPSPILOT WORKFLOW

  Transaction Data
        │
        ▼
┌──────────────────────┐
│ Reconciliation Node  │
│                      │
│ Match transactions   │
│ Detect exceptions    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Exception Detected   │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Policy/RAG Node      │
│                      │
│ Query exception      │
│ Embed query          │
│ Search ChromaDB      │
│ Retrieve policies    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ AI Investigator Node │
│                      │
│ Gemini 2.5 Flash     │
│ + transaction data   │
│ + retrieved policy   │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────────┐
│ Structured Investigation │
│                          │
│ Summary                  │
│ Root Cause               │
│ Possible Causes          │
│ Recommendation           │
│ Confidence               │
└────────────┬─────────────┘
             │
             ▼
┌──────────────────────┐
│  Decision Node       │
│                      │
│ Confidence threshold │
└──────────┬───────────┘
           │
       ┌───┴────────────┐
       ▼                ▼
 HIGH CONFIDENCE    LOW CONFIDENCE
       │                │
       ▼                ▼
 AUTO-RESOLVE       HUMAN REVIEW
                         │
                         ▼
                   Operator Decision
```

---

## Tech Stack

- **Language:** Python
- **LLM:** Google Gemini 2.5 Flash
- **AI Frameworks:** LangChain, LangGraph (where implemented)
- **Retrieval:** RAG, embeddings, ChromaDB
- **Validation:** Pydantic
- **Interface:** Streamlit
- **Data Processing:** Pandas
- **Testing:** Pytest


---

#  Project Structure

```text
opspilot-ai/

agents/
│
├── reconciliation/
├── workflow/
├── policy/

shared/
│
├── investigator/
├── models/

streamlit_app/
│
└── app.py

tests/
outputs/

requirements.txt
README.md
```

---

#  Getting Started

Clone the repository

```bash
git clone https://github.com/sanyarajputt/opspilot-ai.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the application

```bash
streamlit run streamlit_app/app.py
```

---

#  Why OpsPilot AI?

Merchant operations teams spend significant time manually reconciling payments and investigating transaction discrepancies.

OpsPilot AI combines deterministic reconciliation with AI-powered investigation to accelerate exception handling while keeping humans in control of critical decisions.

---

#  Roadmap

- [ ] Streamlit Cloud deployment
- [ ] Analytics dashboard
- [ ] Case history
- [ ] PDF report export
- [ ] multi-agent orchestration
- [ ] REST API
- [ ] Role-based authentication

---

#  Contributing

Contributions, suggestions, and feedback are welcome. Feel free to open an issue or submit a pull request.

---

---

 If you found this project interesting, please consider starring the repository :)
