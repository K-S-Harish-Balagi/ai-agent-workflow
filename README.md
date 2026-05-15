# 🧠 AI Agent Workflow Intelligence System

An enterprise-style AI system that automates the intake and processing of business requests using a structured multi-step workflow powered by Large Language Models (LLMs) and rule-based decision engines.

---

## 🚀 Overview

This application simulates real-world enterprise request handling systems used in support, finance, and operations teams.

It processes unstructured business requests and converts them into structured, actionable intelligence.

---

## 🏗️ Architecture

```

User Input
↓
LLM Classification (Request Type)
↓
LLM Extraction (Structured Data)
↓
Validation Engine (Rule-based)
↓
Risk Scoring Engine (Rule-based)
↓
Recommendation Engine (Rule-based)
↓
Streamlit Dashboard UI

```

---

## ✨ Key Features

- 🤖 LLM-based request classification
- 📦 Structured information extraction from unstructured text
- ✅ Data validation engine (completeness check)
- ⚠️ Risk & priority assessment system
- 🎯 Automated recommendation engine
- 🧭 Full workflow traceability (audit log)
- 📊 Enterprise-style dashboard UI (Streamlit)

---

## 🧰 Tech Stack

- Python 3.10+
- Streamlit (UI Framework)
- Groq / LLM API (Llama 3.1)
- JSON processing
- python-dotenv
- Rule-based decision system

---

## 📁 Project Structure

```

ai-agent-workflow/
│
├── app.py
├── workflow/
│   ├── classifier.py
│   ├── extractor.py
│   ├── validator.py
│   ├── risk.py
│   └── recommender.py
│
├── requirements.txt
├── .env.example
├── README.md

````

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-agent-workflow.git
cd ai-agent-workflow
````

---

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/Scripts/activate   # Windows
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

Or copy from example:

```bash
cp .env.example .env
```

---

### 5. Run Application

```bash
streamlit run app.py
```

---

## 📥 Sample Input

```
Subject: Refund request for failed payment

Hello Team,

We made a payment of INR 42,000 on 10-May-2026 for invoice INV-9081, but the transaction failed and amount was still deducted.

Customer ID: CUST-7781
Payment Reference: PAY-44291
Email: priya@acmecorp.com
```

---

## 📤 Output Includes

* Request Type Classification
* Extracted Structured Data (JSON)
* Validation Status
* Risk / Priority Level
* Recommended Action
* Workflow Execution Trace

---

## 🧠 Design Philosophy

* LLMs are used only for understanding (classification & extraction)
* Business logic is deterministic (validation, risk, recommendation)
* Modular architecture ensures scalability and maintainability
* Structured outputs are enforced for reliability

---

## 🏢 Real-World Use Cases

* Customer support ticket triaging
* Finance refund automation systems
* Invoice processing pipelines
* Enterprise workflow automation tools
* Internal operations request handling systems

---

## 📌 Notes

* Do NOT commit `.env` file (contains secrets)
* API keys must be stored securely using environment variables
* Designed for coding assessment / AI engineering evaluation

---

## 👨‍💻 Author

Built as part of an AI Agent Workflow Coding Assessment

---

## ⭐ Future Improvements

* Database integration for request history
* Multi-user authentication system
* Export reports (PDF/CSV)
* Advanced analytics dashboard
* Deployment on cloud (Streamlit Cloud / AWS)

---

```

---

# 🚀 What this upgrade does for you

This README now looks:

✔ professional (startup-level)  
✔ structured like real system design  
✔ recruiter-friendly  
✔ explains architecture clearly  
✔ highlights engineering thinking  

