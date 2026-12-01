# 🤖 AI Research Assistant

### An Intelligent Multi-Agent Research System Powered by Generative AI

AI Research Assistant is a Python-based application that automates the research process using multiple AI agents. It searches the web for relevant information, summarizes the collected results, and generates a structured research report that users can download as a PDF.

The application provides a simple and interactive interface built with Gradio.

---

## 🚀 Features

- **Web Search Agent:** Searches the internet for relevant information based on the user's research topic.
- **Summarization Agent:** Uses Google's Gemini API to analyze and summarize the collected information.
- **Report Generation Agent:** Generates a structured research report with important sections and references.
- **Interactive Interface:** Provides a user-friendly interface using Gradio.
- **PDF Export:** Allows users to download the generated research report as a PDF.
- **Source References:** Displays links to the sources used during research.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | AI-powered summarization and report generation |
| DuckDuckGo Search | Web information retrieval |
| Gradio | Interactive web interface |
| ReportLab | PDF report generation |
| python-dotenv | Environment variable management |

---

## 🧠 Multi-Agent Architecture

The project follows a multi-agent workflow in which each agent performs a specific task.

1. **Web Search Agent:** Collects relevant information from online sources.
2. **Summarization Agent:** Processes the search results and creates a concise summary.
3. **Report Generation Agent:** Converts the summary into a structured research report.
4. **Gradio Interface:** Displays the results and provides PDF download functionality.

### Workflow

```mermaid
flowchart TD
    A[User enters research topic] --> B[Web Search Agent]
    B --> C[Collect web results]
    C --> D[Summarization Agent]
    D --> E[Generate research summary]
    E --> F[Report Generation Agent]
    F --> G[Create structured report]
    G --> H[Gradio Interface]
    H --> I[Download PDF Report]
```

---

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
├── config.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AnuPrizillaS/AI-Research-Assistant.git
```

### 2. Navigate to the project directory

```bash
cd AI-Research-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your own Google Gemini API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### 7. Run the application

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:7860
```

---

## 💻 How to Use

1. Open the AI Research Assistant application.
2. Enter a topic you want to research.
3. Click **Generate Research Report**.
4. Wait for the AI agents to complete their tasks.
5. View the generated research summary and report.
6. Explore the references and source links.
7. Download the final research report as a PDF.

---

## 🔮 Future Enhancements

- Research history and saved reports.
- Export reports in Word format.
- Improved source verification and citation validation.
- Support for multiple research topics.
- Agent execution progress indicators.
- Enhanced report customization.

---

## 👩‍💻 Project Information

**Project Name:** AI Research Assistant

**Project Category:** Generative AI and Multi-Agent Systems

**Repository:** [AI-Research-Assistant](https://github.com/AnuPrizillaS/AI-Research-Assistant)

**Developed using:** Python, Gemini API and Gradio

---

⭐ If you find this project interesting, consider giving the repository a star!