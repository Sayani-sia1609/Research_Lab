# 🔬 Research Lab

### Your AI-powered research assistant. From a topic to structured research, without the manual digging.

Research Lab is a multi-agent AI research application that automates the process of searching, gathering, reading, and synthesizing information from the web.

Instead of manually browsing through multiple websites, let specialized AI agents collaborate to conduct research and generate meaningful insights.

<sub>🚀 **[TRY RESEARCH LAB LIVE →](https://researclab.streamlit.app)**</sub>

---

## ✨ What Can You Do With Research Lab?

- 🔎 **Automated Web Research** — Search the web for information relevant to your research topic.
- 🤖 **Multi-Agent Collaboration** — Specialized AI agents handle different stages of the research workflow.
- 📖 **Information Gathering** — Retrieve and process relevant web content.
- 🧠 **AI-Powered Synthesis** — Use Google Gemini to transform gathered information into structured research.
- ⚡ **Automated Workflow** — Coordinate the research process through an orchestration layer.

## 🧪 How It Works

Research Lab uses a multi-agent architecture to break down the research process into specialized tasks.

```text
       Research Topic
             |
             ▼
        Search Agent
             |
             ▼
        Tavily Search
             |
             ▼
        Reader Agent
             |
             ▼
        Writer Chain
             |
             ▼
       Gemini LLM
             |
             ▼
      Research Output
```

Each component contributes to a structured workflow, moving from information discovery to AI-generated synthesis.

## 🛠️ Built With

| Technology | Purpose |
|---|---|
| Python | Core development |
| LangChain | Agent and LLM orchestration |
| Google Gemini | AI-powered generation |
| Tavily | Web search integration |
| Streamlit | Interactive web application |
| BeautifulSoup | Web content extraction |
| Requests & lxml | Web scraping and parsing |

## 🏗️ Project Architecture

```text
research_lab/
│
├── frontend.py          # Streamlit interface
├── backend.py           # Research backend
├── orchestration.py     # Workflow coordination
├── agents.py            # Agent definitions and writer chain
└── requirements.txt     # Dependencies
```

## 🎯 Why Research Lab?

Traditional research involves switching between search engines, reading multiple sources, collecting information, and organizing findings.

Research Lab explores how agentic AI systems can streamline this workflow by combining external search tools, specialized agents, and LLM-powered synthesis.

The project demonstrates practical applications of:
- Agentic AI
- Multi-agent systems
- Tool calling and external API integration
- LLM orchestration
- Automated information retrieval

## 🔮 What's Next?

- Source attribution and clickable references.
- Research report export (PDF).
- Research history and saved sessions.
- Parallel agent execution.
- Improved research evaluation and fact verification.

## 👩‍💻 Developer

**Sayani Das**

Computer Science Engineering | AI & ML

[GitHub](https://github.com/Sayani-sia1609) · \

---

⭐ If you find Research Lab interesting, consider starring this repository!

**Ready to research?**

### [🚀 Launch Research Lab](https://researclab.streamlit.app)
