import json

with open('updatedlangchain/research_agent.ipynb', 'r') as f:
    nb = json.load(f)

for cell in nb.get('cells', []):
    if cell.get('cell_type') != 'code':
        continue
    source = "".join(cell.get('source', []))
    
    # Cell 1: Env vars
    if 'GROQ_API_KEY' in source:
        cell['source'] = [
            "import os\n",
            "from dotenv import load_dotenv\n",
            "\n",
            "# Load all API keys from .env file\n",
            "load_dotenv()\n",
            "\n",
            "ANTHROPIC_API_KEY = os.getenv(\"ANTHROPIC_API_KEY\")\n",
            "GOOGLE_API_KEY = os.getenv(\"GOOGLE_API_KEY\")\n",
            "\n",
            "print(\"API Keys loaded successfully!\")"
        ]
    
    # Cell 3: Models
    elif 'ChatGroq' in source:
        cell['source'] = [
            "from langchain_anthropic import ChatAnthropic\n",
            "from langchain_google_genai import ChatGoogleGenerativeAI\n",
            "\n",
            "# Claude model\n",
            "claude_model = ChatAnthropic(\n",
            "    model=\"claude-3-5-sonnet-latest\",\n",
            "    api_key=ANTHROPIC_API_KEY\n",
            ")\n",
            "\n",
            "# Gemini model\n",
            "gemini_model = ChatGoogleGenerativeAI(\n",
            "    model=\"gemini-1.5-flash\",\n",
            "    google_api_key=GOOGLE_API_KEY\n",
            ")\n",
            "\n",
            "print(\"Both models loaded successfully!\")"
        ]
        
    # Cell 4: Agents
    elif 'groq_agent =' in source:
        cell['source'] = [
            "from langgraph.prebuilt import create_react_agent\n",
            "\n",
            "# Claude Agent\n",
            "claude_agent = create_react_agent(\n",
            "    model=claude_model,\n",
            "    tools=[search_web],\n",
            "    prompt=\"You are a helpful research assistant. Use web search to find accurate information and provide clear, concise answers.\",\n",
            ")\n",
            "\n",
            "# Gemini Agent\n",
            "gemini_agent = create_react_agent(\n",
            "    model=gemini_model,\n",
            "    tools=[search_web],\n",
            "    prompt=\"You are a helpful research assistant. Use web search to find accurate information and provide clear, concise answers.\",\n",
            ")\n",
            "\n",
            "print(\"Both agents ready!\")"
        ]
        
    # Cell 5: ask_all_agents
    elif 'def ask_all_agents(' in source:
        cell['source'] = [
            "def ask_all_agents(question: str):\n",
            "    \"\"\"Send the same question to both agents and return their responses.\"\"\"\n",
            "    \n",
            "    print(f\"Question: {question}\\n\")\n",
            "    print(\"=\"*50)\n",
            "    \n",
            "    # Ask Claude\n",
            "    print(\"CLAUDE'S RESPONSE:\")\n",
            "    claude_response = claude_agent.invoke({\"messages\": [{\"role\": \"user\", \"content\": question}]})\n",
            "    claude_answer = claude_response[\"messages\"][-1].content\n",
            "    print(claude_answer)\n",
            "    print(\"=\"*50)\n",
            "    \n",
            "    # Ask Gemini\n",
            "    print(\"GEMINI'S RESPONSE:\")\n",
            "    gemini_response = gemini_agent.invoke({\"messages\": [{\"role\": \"user\", \"content\": question}]})\n",
            "    gemini_answer = gemini_response[\"messages\"][-1].content\n",
            "    print(gemini_answer)\n",
            "    print(\"=\"*50)\n",
            "    \n",
            "    return claude_answer, gemini_answer\n",
            "\n",
            "print(\"Function ready!\")"
        ]
        
    # Cell 6: Test execution
    elif 'ask_all_agents' in source and 'claude_answer' in source:
        cell['source'] = [
            "claude_answer, gemini_answer = ask_all_agents(\"Who is Alan Turing and what did he contribute to computer science?\")"
        ]

# Clear execution count and outputs to make it clean
for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        cell['outputs'] = []
        cell['execution_count'] = None

with open('updatedlangchain/research_agent.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)

print("Notebook refactored")
