#!/usr/bin/env python
# coding: utf-8

# In[1]:


import os
from dotenv import load_dotenv

# Load all API keys from .env file
load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

print("API Keys loaded successfully!")


# In[2]:


import warnings
warnings.filterwarnings("ignore")

from langchain.tools import tool
from ddgs import DDGS

@tool
def search_web(query: str) -> str:
    """Search the web for information about a topic and return a summary."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
            if not results:
                return f"No results found for '{query}'"

            # Combine the top 3 results into one response
            output = ""
            for r in results:
                output += f"Title: {r['title']}\n"
                output += f"Summary: {r['body']}\n\n"
            return output
    except Exception as e:
        return f"Error searching the web: {str(e)}"

print("Web search tool ready!")


# In[3]:


from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI

# Claude model
claude_model = ChatAnthropic(
    model="claude-sonnet-4-6",
    api_key=ANTHROPIC_API_KEY
)


# Gemini model
gemini_model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY
)

print("All 2 models loaded successfully!")


# In[4]:


from langgraph.prebuilt import create_react_agent

# Claude Agent
claude_agent = create_react_agent(
    model=claude_model,
    tools=[search_web],
    prompt="You are a helpful research assistant. Use web search to find accurate information and provide clear, concise answers.",
)

# Gemini Agent
gemini_agent = create_react_agent(
    model=gemini_model,
    tools=[search_web],
    prompt="You are a helpful research assistant. Use web search to find accurate information and provide clear, concise answers.",
)

print("All 2 agents ready!")


# In[ ]:


def ask_all_agents(question: str):
    """Send the same question to both agents and return their responses."""

    print(f"Question: {question}\n")
    print("="*50)

    # Ask Claude
    print("CLAUDE'S RESPONSE:")
    claude_response = claude_agent.invoke({"messages": [{"role": "user", "content": question}]})
    claude_answer = claude_response["messages"][-1].content
    print(claude_answer)
    print("="*50)

    # Ask Gemini
    print("GEMINI'S RESPONSE:")
    gemini_response = gemini_agent.invoke({"messages": [{"role": "user", "content": question}]})
    gemini_raw = gemini_response["messages"][-1].content
    print(f"DEBUG - Gemini raw: {gemini_raw}")
    # Extract clean text from Gemini's response
    if isinstance(gemini_raw, list):
        gemini_answer = " ".join([block.get("text", "") for block in gemini_raw if isinstance(block, dict)])
    else:
        gemini_answer = gemini_raw
    print(gemini_answer)
    print("="*50)

    return claude_answer, gemini_answer

print("Function ready!")


# In[6]:


def judge_responses(question: str, claude_answer: str, gemini_answer: str) -> str:
    """Use Claude as a judge to evaluate and compare both responses."""

    judge_prompt = f"""You are an expert AI judge. Your job is to evaluate two responses to the same question and determine which is better.

Question asked: {question}

RESPONSE A (Claude):
{claude_answer}

RESPONSE B (Gemini):
{gemini_answer}

Please evaluate both responses based on:
1. Accuracy and correctness
2. Completeness and depth
3. Clarity and organization
4. Overall usefulness

Then declare a winner and explain why in 3-4 sentences."""

    judge = claude_model.invoke(judge_prompt)
    return judge.content

print("Judge agent ready!")


# In[7]:


def research_pipeline(question: str):
    """
    Full Multi-Model Research Agent Pipeline:
    1. Ask Claude and Gemini the question
    2. Judge which response is better
    3. Return a full report
    """
    print("\n" + "="*60)
    print("🤖 MULTI-MODEL RESEARCH AGENT")
    print("="*60)

    # Step 1: Get answers from both agents
    claude_answer, gemini_answer = ask_all_agents(question)

    # Step 2: Judge the responses
    print("\nJUDGE IS EVALUATING BOTH RESPONSES...")
    print("="*60)
    verdict = judge_responses(question, claude_answer, gemini_answer)

    print("JUDGE'S VERDICT:")
    print("="*60)
    print(verdict)
    print("="*60)
    print("✅ RESEARCH COMPLETE!")

    return {
        "question": question,
        "claude_answer": claude_answer,
        "gemini_answer": gemini_answer,
        "verdict": verdict
    }

print("Research pipeline ready!")


# In[8]:


import warnings
warnings.filterwarnings("ignore")

# Just ask one question and stop
question = input("Enter your question: ")

if question.strip() == "":
    print("Please enter a valid question!")
else:
    research_pipeline(question)

