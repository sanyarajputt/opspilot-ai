OpsPilot AI

### Enterprise AI Merchant Operations Platform

OpsPilot AI is an AI-powered merchant operations platform that automates transaction reconciliation, investigates payment exceptions using LLMs, and assists operations teams with explainable, human-in-the-loop decision support.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![License](https://img.shields.io/badge/License-MIT-green)
##  Demo

 **Demo Video:** *https://youtu.be/0VRmgT-9Iw0*

 **GitHub:** https://github.com/sanyarajputt/opspilot-ai

---
## Major Achievments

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

# Tech Stack

### Backend

- Python
- Pandas
- Pydantic

### AI

- Google Gemini
- Prompt Engineering

### Frontend

- Streamlit

### Development

- Git
- GitHub
- VS Code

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
- [ ] LangGraph multi-agent orchestration
- [ ] REST API
- [ ] Role-based authentication

---

#  Contributing

Contributions, suggestions, and feedback are welcome. Feel free to open an issue or submit a pull request.

---

---

 If you found this project interesting, please consider starring the repository :)
