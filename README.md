
# 🧩 TaskWeave – Agentic Workflow Orchestrator

**Tech Stack:** FastAPI · React (Vite) · LangChain · OpenAI API · Pydantic v2 · Uvicorn

TaskWeave is a **full-stack agentic AI system** that converts natural-language goals into executable workflows.
The agent interprets complex instructions, plans sub-tasks, and invokes integrated tools — such as file reading, note management, and contextual searches — to deliver an autonomous, step-by-step result pipeline.

Built with **FastAPI** and **LangChain**, TaskWeave’s backend manages prompt orchestration, tool invocation, and event tracking. The **React (Vite)** frontend provides a lightweight dashboard that displays each agentic step in real-time, letting users see exactly how decisions unfold.

### ✨ Features

* **Autonomous workflow execution** from plain-language commands.
* **Integrated tools** for file reading, saving/retrieving notes, simulated web search, and task delays.
* **Event stream feedback**: users view each agent step in real-time.
* **Modular architecture** built for extension (RAG, LangGraph, real API integrations).
* Fully **local setup** with `.env`-based key management and hot reload for both backend & frontend.

### ⚙️ Setup

```bash
# Backend
cd backend
python -m venv .venv && .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend
cd ../frontend
npm i
npm run dev
```

### 📈 Vision

TaskWeave demonstrates how **LLM agents can evolve from passive responders to active problem-solvers**, integrating language understanding with real-world tool use — a direction central to the next generation of AI-powered enterprise solutions.

