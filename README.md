# 🤖 Multi-Agent AI Research System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/LangChain-Agentic%20AI-green?style=for-the-badge">
  <img src="https://img.shields.io/badge/Google-Gemini-red?style=for-the-badge&logo=google">
  <img src="https://img.shields.io/badge/Streamlit-Deployed-ff4b4b?style=for-the-badge&logo=streamlit">
  <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge">
</p>

A production-ready **Multi-Agent AI Research System** built using **LangChain**, **Google Gemini**, **Tavily Search**, **BeautifulSoup**, and **Streamlit**.

The application employs multiple AI agents that collaborate to perform web research, extract relevant information, generate structured reports, and review the final output for quality.

---

## 🌐 Live Demo

🚀 **Try the App Here**

**https://multi-agent-research-2026.streamlit.app/**

---

## ✨ Features

- 🔍 Intelligent Web Search using Tavily Search
- 📖 Content Extraction using BeautifulSoup
- 🤖 Multi-Agent Workflow with LangChain
- ✍️ AI Writer Agent for structured reports
- 📝 Critic Agent for reviewing and improving reports
- 📊 Clean and Interactive Streamlit Interface
- ⚡ Powered by Google Gemini
- 📄 Well-formatted research reports
- 🔄 End-to-End automated research pipeline

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| LangChain | Multi-Agent Orchestration |
| Google Gemini | Large Language Model |
| Tavily Search API | Web Search |
| BeautifulSoup | Web Scraping |
| Streamlit | User Interface |
| Pydantic | Data Validation |
| python-dotenv | Environment Variables |

---

## 📂 Project Structure

```text
Multi-Agent-AI-Research-System/
│
├── agents/
│   ├── search_agent.py
│   ├── reader_agent.py
│   ├── writer_agent.py
│   └── critic_agent.py
│
├── prompts/
├── tools/
├── app.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/manish0x1/Multi-Agent-AI-Research-System.git

cd Multi-Agent-AI-Research-System
```

Create Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file

```env
GOOGLE_API_KEY=your_google_api_key

TAVILY_API_KEY=your_tavily_api_key
```

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

Application runs on

```text
http://localhost:8501
```

---

## 🔄 System Workflow

```text
                User Query
                     │
                     ▼
          🔍 Search Agent
                     │
                     ▼
          📖 Reader Agent
                     │
                     ▼
          ✍️ Writer Agent
                     │
                     ▼
          📝 Critic Agent
                     │
                     ▼
      📄 Final Research Report
```

---

## 📸 Application Preview

> Add screenshots here

```
assets/
├── home.png
├── output.png
```

---

## 🚀 Future Improvements

- PDF Report Export
- Citation Support
- Research History
- Multi-LLM Support
- Memory-enabled Agents
- Async Agent Execution
- Vector Database Integration

---

## 👨‍💻 Author

### Manish Mahawar

💼 Software Developer | AI Engineer | GenAI | LangChain | RAG | Agentic AI

**GitHub**

https://github.com/manish0x1

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.
