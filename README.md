# 🤖 Multi-Model Research Agent

A multi-agent AI system that autonomously researches any given question using both Claude and Gemini in parallel. It then employs an LLM-as-a-Judge pattern to evaluate the responses and declare the best answer. The project includes both a Jupyter Notebook for experimentation and a fully functional Streamlit web application.

## ✨ Features

- **Multi-model AI research** using Claude and Gemini
- **Web search tool** using DuckDuckGo for real-time information retrieval
- **LLM-as-a-Judge evaluation system** to autonomously compare and rank answers
- **Streamlit web app frontend** for a clean, professional, and interactive UI
- **Built with LangChain and LangGraph** for robust agent orchestration

## 🛠 Tech Stack

- **Python 3**
- **LangChain & LangGraph** (Agent orchestration and tool binding)
- **Streamlit** (Web frontend)
- **DuckDuckGo Search (`ddgs`)** (Web scraping and search)
- **Anthropic API** (Claude 3.5 Sonnet)
- **Google GenAI API** (Gemini 2.5 Flash)
- **python-dotenv** (Environment variable management)

## 🚀 Setup

Follow these steps to install and run the project on your local machine:

**1. Clone the repository**
```bash
git clone https://github.com/Bjay4910/multi-model-research-agent.git
cd multi-model-research-agent
```

**2. Set up a virtual environment**
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Configure API Keys**
Create a `.env` file in the root directory and add your API keys. **Note: API keys are strictly required for both Anthropic and Google.**
```env
ANTHROPIC_API_KEY="your_anthropic_api_key_here"
GOOGLE_API_KEY="your_google_api_key_here"
```

**5. Run the Application**
Navigate to the application folder and start the Streamlit server:
```bash
cd updatedlangchain
streamlit run app.py
```

## 🧠 How it Works

The pipeline follows a robust multi-agent architecture:
1. **User asks a question** via the Streamlit interface or Jupyter notebook.
2. **Claude and Gemini both research it** independently. They are equipped with a DuckDuckGo web search tool to find real-time, accurate information.
3. **A Judge Agent evaluates both responses** based on accuracy, completeness, and clarity.
4. **The best answer is displayed** alongside the judge's detailed reasoning and the individual responses from both models.

## 📂 Project Structure

```text
multi-model-research-agent/
├── .env                  # API keys (not committed to git)
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
└── updatedlangchain/
    ├── app.py            # Streamlit frontend & agent logic
    └── research_agent.ipynb # Interactive Jupyter Notebook for experimentation
```
