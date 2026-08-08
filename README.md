OpsPilot AI

### Enterprise AI Merchant Operations Platform

OpsPilot AI is an AI-powered merchant operations platform that automates transaction reconciliation, investigates payment exceptions using LLMs, and assists operations teams with explainable, human-in-the-loop decision support.


## 🎥 Demo

📹 **Demo Video:** *https://youtu.be/0VRmgT-9Iw0*

 **GitHub:** https://github.com/sanyarajputt/opspilot-ai

---


#  Features

### 🔍 Intelligent Reconciliation
- Compares Bank Statement vs Gateway Transactions
- Detects:
  - ✅ Matched Transactions
  - 💰 Amount Mismatches
  - 📅 Date Mismatches
  - ❌ Missing Bank Transactions
  - ❌ Missing Gateway Transactions

### 🤖 AI Investigation Agent

For every detected exception, OpsPilot AI automatically:

- Generates a concise investigation summary
- Identifies probable root causes
- Suggests possible explanations
- Recommends next actions
- Assigns confidence scores

### 👨‍💼 Human Review Dashboard

Operations teams can:

- Review AI findings
- Inspect transaction details
- Follow investigation timeline
- Approve / Reject / Override recommendations

---

# 🏗 System Architecture

```text
                    CSV Upload
                         │
      ┌──────────────────┴──────────────────┐
      │                                     │
 Bank Statement                      Gateway Logs
      │                                     │
      └──────────────────┬──────────────────┘
                         │
                Reconciliation Engine
                         │
             Exception Detection Engine
                         │
                AI Investigation Agent
                         │
                 Decision Recommendation
                         │
              Human Review Dashboard
```

---

# ⚙️ Workflow

```text
Upload CSVs
      │
      ▼
Load Transactions
      │
      ▼
Reconcile Records
      │
      ▼
Detect Exceptions
      │
      ▼
AI Investigation
      │
      ▼
Root Cause Analysis
      │
      ▼
Decision Recommendation
      │
      ▼
Human Review
```

---

# 🛠 Tech Stack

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

# 📂 Project Structure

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

# 🚀 Getting Started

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

# 💡 Why OpsPilot AI?

Merchant operations teams spend significant time manually reconciling payments and investigating transaction discrepancies.

OpsPilot AI combines deterministic reconciliation with AI-powered investigation to accelerate exception handling while keeping humans in control of critical decisions.

---

# 🚀 Roadmap

- [ ] Streamlit Cloud deployment
- [ ] Analytics dashboard
- [ ] Case history
- [ ] PDF report export
- [ ] LangGraph multi-agent orchestration
- [ ] REST API
- [ ] Role-based authentication

---

# 🤝 Contributing

Contributions, suggestions, and feedback are welcome. Feel free to open an issue or submit a pull request.

---

---

⭐ If you found this project interesting, consider starring the repository!
