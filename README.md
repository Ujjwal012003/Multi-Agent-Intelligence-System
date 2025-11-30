# 🧠 Central Intelligence System

## 📖 Overview

The **Central Intelligence System** is a powerful Multi-Agent Operating System built with **Streamlit**, **CrewAI**, and **OpenAI**. It serves as a unified interface to interact with various specialized AI agents, each designed to perform complex tasks ranging from financial analysis to simulating a digital persona.

This project demonstrates the power of **Agentic AI**, where autonomous agents collaborate, research, and reason to deliver high-quality results.

---

## 🤖 Agents & Capabilities

The system features four distinct modes, each powered by a specialized agent or crew:

### 1. 📊 Financial Analyst
*   **What it does:** Conducts deep-dive research and analysis on any public company.
*   **How it works:**
    *   Uses **CrewAI** to orchestrate two agents: a **Researcher** and an **Analyst**.
    *   **Researcher:** Scours the web using `SerperDevTool` to find the latest news, financial reports, and market sentiment.
    *   **Analyst:** Synthesizes the researcher's findings into a comprehensive report, highlighting risks, opportunities, and a final investment verdict.

### 2. ⚖️ Debate Arena
*   **What it does:** Simulates a debate between AI agents on any given topic.
*   **How it works:**
    *   Uses **CrewAI** to manage a **Debater** and a **Judge**.
    *   The **Debater** formulates arguments for and against the topic, researching facts to support each side.
    *   The **Judge** evaluates the arguments based on logic, evidence, and persuasion to render a final verdict.

### 3. 👤 Digital Twin
*   **What it does:** Creates a digital replica of a person that can chat with users, answering questions based on their resume and bio.
*   **How it works:**
    *   **RAG (Retrieval-Augmented Generation):** Ingests a PDF resume and a bio summary.
    *   **Persona Simulation:** Uses **OpenAI** with a specific system prompt to act as the user, answering professional questions and even collecting contact info from visitors.

### 4. 🎯 Recruitment Agent
*   **What it does:** Analyzes a candidate's resume against a specific Job Description (JD) to determine fit.
*   **How it works:**
    *   Extracts text from the uploaded Resume PDF.
    *   Uses **OpenAI** to compare the resume skills and experience against the JD requirements.
    *   Outputs a **Match Score**, **Strengths**, **Weaknesses**, and a **Hiring Recommendation**.

---

## 🛠️ Tech Stack

*   **Frontend:** [Streamlit](https://streamlit.io/) (for the web interface)
*   **Orchestration:** [CrewAI](https://crewai.com/) (for managing multi-agent workflows)
*   **LLM:** [OpenAI GPT-4o-mini](https://openai.com/) (for intelligence and reasoning)
*   **Tools:**
    *   `SerperDevTool`: For Google Search capabilities.
    *   `pypdf`: For reading PDF documents.

---

## 🚀 Getting Started

### Prerequisites

1.  **Python 3.10+** installed on your system.
2.  **API Keys**: You will need the following keys:
    *   `OPENAI_API_KEY`: For the LLM.
    *   `SERPER_API_KEY`: For web search (required for Financial & Debate agents).
    *   `PUSHOVER_USER` & `PUSHOVER_TOKEN`: (Optional) For the Digital Twin to send mobile notifications.

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Ujjwal012003/Multi-Agent-Intelligence-System.git
    cd Multi-Agent-Intelligence-System
    ```

2.  **Create a Virtual Environment** (recommended):
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**:
    *   Create a file named `.env` in the root directory.
    *   Add your API keys:
        ```env
        OPENAI_API_KEY=sk-...
        SERPER_API_KEY=...
        PUSHOVER_USER=...
        PUSHOVER_TOKEN=...
        ```

### Running the Application

1.  Start the Streamlit app:
    ```bash
    streamlit run app.py
    ```

2.  The application will open automatically in your browser at `http://localhost:8501`.

---

## 📂 Project Structure

```
Central_Intelligence/
├── agents/                 # Source code for all agents
│   ├── debate_crew/        # Logic for Debate Arena
│   ├── digital_twin/       # Logic for Digital Twin
│   ├── financial_crew/     # Logic for Financial Analyst
│   └── recruitment_agent/  # Logic for Recruitment Agent
├── app.py                  # Main Streamlit application entry point
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (API Keys)
└── .gitignore              # Files to ignore in version control
```
