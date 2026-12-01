# 🔍 AI Research Assistant

### Your Intelligent Multi-Agent Research Companion

An AI-powered research assistant that automates the research process using multiple specialized AI agents. It searches the web for relevant information, summarizes the findings, and generates a structured research report on any given topic.

## 🚀 Live Application

**Try the application here:**

👉 [AI Research Assistant – Live Demo](https://ai-research-assistant-qwrbuh9yrxznrcrlxxwhch.streamlit.app/)

The application is deployed using **Streamlit Community Cloud**.

## 📌 Project Overview

Researching a topic manually can be time-consuming because it involves searching multiple sources, collecting information, analyzing content, and preparing a report.

The AI Research Assistant simplifies this process through a multi-agent architecture in which each AI agent performs a specific task.

Users simply enter a research topic, and the system automatically:

1. Searches the web for relevant information.
2. Collects useful research results.
3. Summarizes the collected information using AI.
4. Generates a structured research report.
5. Provides source links for further reference.
6. Allows users to download the generated report.

## ✨ Key Features

- **Automated Web Search:** Retrieves relevant information from the web based on the user's research topic.
- **AI-Powered Summarization:** Converts collected information into concise and meaningful summaries.
- **Multi-Agent Architecture:** Uses three specialized agents to complete the research workflow.
- **Research Report Generation:** Creates structured reports from the summarized information.
- **Source References:** Displays links to the websites used during research.
- **Report Download:** Allows users to download the generated research report.
- **Interactive Web Interface:** Provides a simple and user-friendly interface built with Streamlit.
- **Cloud Deployment:** Accessible online through a public Streamlit application link.

## 🧠 Multi-Agent Architecture

The project consists of three specialized AI agents:

### 1. Web Search Agent
- Searches the internet for relevant information.
- Collects useful research results.
- Identifies relevant source links.

### 2. Summarization Agent
- Processes the information collected by the Search Agent.
- Uses Google's Gemini AI to generate concise summaries.
- Extracts the important points from the research results.

### 3. Report Generation Agent
- Receives the summarized research information.
- Organizes the findings into a structured format.
- Generates the final research report.

## 🔄 Workflow

```mermaid
flowchart TD
    A[User Enters Research Topic] --> B[Web Search Agent]
    B --> C[Collect Relevant Information]
    C --> D[Summarization Agent]
    D --> E[AI-Powered Summary]
    E --> F[Report Generation Agent]
    F --> G[Structured Research Report]
    G --> H[Display Results in Streamlit]
    H --> I[Download Report]
    H --> J[View Source Links]
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Google Gemini API | AI-powered summarization and report generation |
| DDGS | Web search functionality |
| Gradio | Original web interface |
| python-dotenv | Environment variable management |
| ReportLab | PDF generation in the original application |
| Git & GitHub | Version control and source code hosting |
| Streamlit Community Cloud | Application deployment |

## 📂 Project Structure

```text
AI-Research-Assistant/
│
├── agents/
│   ├── __init__.py
│   ├── search_agent.py
│   ├── summarizer_agent.py
│   └── report_agent.py
│
├── app.py
├── streamlit_app.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

### File Description

- `agents/search_agent.py` – Performs web searches and collects relevant information.
- `agents/summarizer_agent.py` – Summarizes the collected research information using Gemini AI.
- `agents/report_agent.py` – Generates a structured research report.
- `app.py` – Original Gradio application.
- `streamlit_app.py` – Streamlit application used for the live deployment.
- `config.py` – Manages application configuration and API key access.
- `requirements.txt` – Contains the Python dependencies required by the project.
- `.env` – Stores the Gemini API key for local development.
- `.gitignore` – Prevents sensitive and unnecessary files from being uploaded to GitHub.

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

- Python 3.10 or later
- Git
- Visual Studio Code (recommended)
- Google Gemini API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/AnuPrizillaS/AI-Research-Assistant.git
```

### Step 2: Navigate to the Project Directory

```bash
cd AI-Research-Assistant
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the Gemini API Key

Create a `.env` file in the root directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your actual Gemini API key.

**Important:** Never upload your API key or `.env` file to GitHub.

### Step 6: Run the Application

To launch the Streamlit application:

```bash
streamlit run streamlit_app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

- Source Code: [GitHub Repository](https://github.com/AnuPrizillaS/AI-Research-Assistant)
- Live Application: [Open AI Research Assistant](https://ai-research-assistant-qwrbuh9yrxznrcrlxxwhch.streamlit.app/)

The application uses Streamlit secrets to securely access the Gemini API key in the deployed environment.

## 🔐 Security

- API keys are stored in environment variables.
- The `.env` file is excluded from version control.
- Streamlit Cloud secrets are used for deployed application configuration.
- Sensitive credentials should never be committed to the public repository.

## 🔮 Future Enhancements

- Export research reports in PDF and DOCX formats.
- Add citation generation and reference formatting.
- Support multiple research topics and comparative analysis.
- Add conversation history and saved research reports.
- Integrate additional AI models.
- Improve research accuracy through source verification.
- Add multilingual research support.

## 🎯 Learning Outcomes

Through this project, I explored:

- Generative AI and Large Language Models (LLMs).
- Building applications using Google's Gemini API.
- Multi-agent workflow design.
- Web search integration.
- AI-powered text summarization.
- Automated report generation.
- Python application development.
- GitHub version control.
- Deploying AI applications using Streamlit Community Cloud.

## 👩‍💻 Author

**Anu Prizilla S**

GitHub: [AnuPrizillaS](https://github.com/AnuPrizillaS)

Project Repository: [AI Research Assistant](https://github.com/AnuPrizillaS/AI-Research-Assistant)

---

⭐ If you find this project interesting, consider giving the repository a star!