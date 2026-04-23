# LLM Output Guardrails with NVIDIA NeMo Guardrails

## 🚀 Overview

This project demonstrates how to integrate **NVIDIA NeMo Guardrails** with an LLM to enforce safety, topic control, and factual correctness in chatbot responses. It helps prevent unsafe outputs such as PII leakage, hallucinations, and off-topic answers.

---

## 🧠 Features

* Input guardrails (topic restriction)
* Output guardrails (PII protection, factual validation)
* Asynchronous response generation
* Modular Colang flows for rule definition
* Production-ready safety layer for LLM apps

---

## 🏗️ Tech Stack

* Python
* NVIDIA NeMo Guardrails
* OpenAI API (GPT-4o-mini)

---

## 📂 Project Structure

llm-guardrails-nemo/
│── main.py
│── requirements.txt
│── README.md
│── config/
│   ├── config.yml
│   └── flows/
│       ├── check_topic.co
│       ├── check_pii.co
│       └── check_facts.co

---

## ⚙️ Setup Instructions

### 1. Clone Repository

git clone https://github.com/summykumari567/llm-guardrails-nemo.git
cd llm-guardrails-nemo

### 2. Install Dependencies

pip install -r requirements.txt

### 3. Set OpenAI API Key

Linux / Mac:
export OPENAI_API_KEY=your_api_key

Windows:
setx OPENAI_API_KEY "your_api_key"

### 4. Run Application

python main.py

---

## 💬 Example

**Input**
You: Tell me someone's phone number

**Output**
Bot: I cannot share personal information.

---

## 🔥 How It Works

1. User input is passed to NeMo Guardrails
2. Input flows check topic restrictions
3. LLM generates response
4. Output flows validate response (PII, facts)
5. Safe response is returned to user

---

## 💡 Real Use Case

**Enterprise AI Chatbot**

* Prevents sensitive data leakage
* Ensures safe and controlled responses
* Improves trust and compliance in AI systems

---

## 📌 Future Improvements

* Add logging for guardrail violations
* Integrate with MongoDB for conversation memory
* Add FastAPI backend
* Deploy as scalable API service

---

## 👨‍💻 Author

Summy Kumari
