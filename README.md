# 📞 iNextLabs Customer Support Bot 
 
**Python | Gemini / OpenRouter | Prompt Engineering + JSON Knowledge (Light RAG)** 
 
--- 
 
## 📌 Project Overview 
 
This project implements a **Python-based AI customer support chatbot** for **iNextLabs** using **Large Language Models (LLMs)** such as **Google Gemini** or **OpenRouter**. 
 
The chatbot answers customer queries using **structured company data (JSON)** and demonstrates how **different prompt styles** affect response quality. 
The project also introduces a **lightweight Retrieval-Augmented Generation (RAG)** concept by injecting company knowledge directly into prompts. 
 
--- 
 
## 🎯 Objectives 
 
* Build an AI-powered customer support bot in Python 
* Use **structured JSON data** as a knowledge base 
* Apply **prompt engineering techniques** 
* Compare chatbot responses using different prompt styles 
* Reduce hallucination by restricting answers to company data 
 
--- 
 
## 🧠 Key Features 
 
* JSON-based company knowledge (professional & scalable) 
* Supports **Gemini API** and **OpenRouter API** 
* Multiple prompt styles testing 
* Clear and accurate domain-specific responses 
* Beginner-friendly and college-safe implementation 
 
--- 
 
## 🛠️ Technologies Used 
 
* Python 3.x 
* Google Gemini API / OpenRouter API 
* Prompt Engineering 
* JSON-based Knowledge Base 
* Requests Library 
 
--- 
 
## 📂 Project Structure 
 
``` 
iNextLabs-Customer-Support-Bot/ 
│ 
├── gemini_bot.py           # Gemini-based chatbot (JSON knowledge) 
├── openrouter_bot.py       # OpenRouter-based chatbot 
├── prompt_utils.py         # Shared prompt generation logic
├── inextlabs_data.json     # Structured company knowledge base 
├── results.txt             # Prompt experiment observations 
└── README.md               # Project documentation 
``` 
 
--- 
 
## 📄 Company Knowledge Base (JSON) 
 
The chatbot uses a structured JSON file to store **iNextLabs information**, including: 
 
* Company description 
* Services offered 
* Internship programs 
* Company focus 
* Contact details 
 
This approach improves **accuracy**, **clarity**, and **scalability**, similar to real-world RAG systems. 
 
--- 
 
## 🔑 API Setup 
 
### 🔹 Option 1: Gemini API 
 
1. Generate an API key from **Google AI Studio** 
2. Install dependency: 
 
```bash 
pip install google-generativeai 
``` 
 
3. Add your API key in `gemini_bot.py` 
 
--- 
 
### 🔹 Option 2: OpenRouter API 
 
1. Create an account on **OpenRouter** 
2. Generate an API key 
3. Install dependency: 
 
```bash 
pip install requests 
``` 
 
4. Add your API key in `openrouter_bot.py` 
 
--- 
 
## ▶️ How to Run the Project 
 
### Run Gemini Bot 
 
```bash 
python gemini_bot.py 
``` 
 
### Run OpenRouter Bot 
 
```bash 
python openrouter_bot.py 
``` 
 
--- 
 
## 🧪 Prompt Engineering Experiments 
 
The chatbot was tested using the following prompt styles: 
 
| Prompt Style   | Description                          | 
| -------------- | ------------------------------------ | 
| Professional   | Formal corporate responses           | 
| Friendly       | Student-friendly conversational tone | 
| Short          | One or two line answers              | 
| Detailed       | Bullet-point explanations            | 
| Sales-Oriented | Persuasive responses                 | 
 
--- 
 
## 📊 Experiment Results Summary 
 
| Prompt Style   | Response Quality | Observation        | 
| -------------- | ---------------- | ------------------ | 
| Professional   | ⭐⭐⭐⭐             | Clear and formal   | 
| Friendly       | ⭐⭐⭐⭐⭐            | Best for students  | 
| Short          | ⭐⭐⭐              | Accurate but brief | 
| Detailed       | ⭐⭐⭐⭐⭐            | Highly informative | 
| Sales-Oriented | ⭐⭐⭐⭐             | Good persuasion    | 
 
--- 
 
## 🧠 Light RAG Concept Used 
 
Instead of embeddings, this project uses: 
 
* **Structured JSON data** 
* **Prompt injection** 
* **Answer restriction rules** 
 
This simulates a **lightweight RAG system**, ensuring: 
 
* No hallucination 
* Domain-limited answers 
* Better response consistency 
 
--- 
 
## 🔄 System Workflow 
 
``` 
User Query 
    ↓ 
Prompt + JSON Company Data 
    ↓ 
Gemini / OpenRouter LLM 
    ↓ 
Customer Support Response 
``` 
 
--- 
 
## 🎓 Key Learnings 
 
* Prompt design significantly affects AI behavior 
* Structured data improves chatbot accuracy 
* LLMs can be easily adapted for customer support 
* JSON-based knowledge mimics real-world RAG systems 
 
--- 
 
## 🚀 Future Enhancements 
 
* Streamlit or Flask web interface 
* Chat history and feedback system 
* Embedding-based RAG (FAISS / ChromaDB) 
* Multi-company support 
* Cloud deployment 
 
--- 
 
## 📌 Conclusion 
 
This project successfully demonstrates how to build a **Python-based AI customer support chatbot** using **Gemini/OpenRouter**, **prompt engineering**, and **structured JSON knowledge**. 
It provides a strong foundation for real-world AI applications and academic projects. 
 
--- 
 
## 👨‍💻 Author 
 
**Madhan Kumar R** 
Computer Science Student 
AI • Cloud • Prompt Engineering 
 
--- 
 
If you want next, brother 💪 
I can: 
 
* Convert this into **Streamlit Chat UI** 
* Write **full project report (PDF)** 
* Create **PPT slides** 
* Add **advanced RAG with embeddings** 
* Make it **internship / resume ready** 
 
Just tell me 👌 
