import os
import streamlit as st
import warnings
from dotenv import load_dotenv

# Suppress duckduckgo warnings
warnings.filterwarnings("ignore", category=RuntimeWarning, module="duckduckgo_search")
warnings.filterwarnings("ignore", message=".*duckduckgo_search.*renamed.*ddgs.*")
warnings.filterwarnings("ignore", message=".*ddgs.*")

from langchain.tools import tool
from ddgs import DDGS
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

# Load environment variables
load_dotenv()
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

@tool
def search_web(query: str) -> str:
    """Search the web for information about a topic and return a summary."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
            if not results:
                return f"No results found for '{query}'"
            
            output = ""
            for r in results:
                output += f"Title: {r['title']}\n"
                output += f"Summary: {r['body']}\n\n"
            return output
    except Exception as e:
        return f"Error searching the web: {str(e)}"

@st.cache_resource
def setup_models():
    """Initialize models and agents once using Streamlit caching."""
    claude_model = ChatAnthropic(
        model="claude-sonnet-4-6",
        api_key=ANTHROPIC_API_KEY
    )
    gemini_model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY
    )
    
    prompt = "You are a helpful research assistant. Use web search to find accurate information and provide clear, concise answers."
    
    claude_agent = create_react_agent(
        model=claude_model,
        tools=[search_web],
        prompt=prompt,
    )
    
    gemini_agent = create_react_agent(
        model=gemini_model,
        tools=[search_web],
        prompt=prompt,
    )
    
    return claude_agent, gemini_agent, claude_model

def ask_claude(claude_agent, question: str) -> str:
    claude_response = claude_agent.invoke({"messages": [{"role": "user", "content": question}]})
    claude_answer = claude_response["messages"][-1].content
    claude_answer = claude_answer[:1500] + "..." if len(claude_answer) > 1500 else claude_answer
    return claude_answer

def ask_gemini(gemini_agent, question: str) -> str:
    gemini_response = gemini_agent.invoke({"messages": [{"role": "user", "content": question}]})
    gemini_raw = gemini_response["messages"][-1].content
    if isinstance(gemini_raw, list):
        gemini_answer = " ".join([block.get("text", "") for block in gemini_raw if isinstance(block, dict)])
    else:
        gemini_answer = gemini_raw
    return gemini_answer

def judge_responses(claude_model, question: str, claude_answer: str, gemini_answer: str) -> str:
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

# ==========================================
# UI Design
# ==========================================
st.set_page_config(page_title="Multi-Model Research Agent", page_icon="🤖", layout="wide")

st.title("🤖 Multi-Model Research Agent")
st.subheader("Powered by Claude & Gemini with AI Judge")

# Main Input
question = st.text_input("Enter your research question:", placeholder="e.g. Who is Alan Turing and what did he contribute to computer science?")

if st.button("Research", type="primary"):
    if not question.strip():
        st.warning("Please enter a valid question!")
    else:
        with st.spinner("Initializing AI Agents..."):
            claude_agent, gemini_agent, claude_model = setup_models()
        
        with st.spinner("Claude and Gemini are researching..."):
            # Run agents sequentially
            claude_answer = ask_claude(claude_agent, question)
            gemini_answer = ask_gemini(gemini_agent, question)
        
        with st.spinner("AI Judge is evaluating the responses..."):
            verdict = judge_responses(claude_model, question, claude_answer, gemini_answer)
        
        # Display Results
        st.success("✅ Research Complete!")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Claude's Response")
            st.info(claude_answer) # Blue box
            
        with col2:
            st.markdown("### Gemini's Response")
            st.success(gemini_answer) # Green box
            
        st.markdown("### ⚖️ Judge's Verdict")
        st.warning(verdict) # Yellow box
