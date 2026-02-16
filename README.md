# WebPilot - CLI Browser Automation Agent

A minimal LLM-powered browser automation agent built from scratch using:

- **OpenAI tool-calling**
- **Playwright (Python sync API)**
- A custom-built agent loop (no agent frameworks)
- Structured page affordance extraction

This project demonstrates how to design and implement a browser-based AI agent without relying on abstractions like LangChain or AutoGen.

---

## 🚀 Overview

This agent takes a natural language instruction via CLI and:

1. Uses an LLM to decide the next browser action  
2. Executes the action using Playwright  
3. Extracts structured information about the page  
4. Feeds observations back to the LLM  
5. Repeats until the goal is achieved  

### Architecture

```
User Prompt
↓
LLM (Planner + Tool Selector)
↓
Tool Call
↓
Playwright (Execution)
↓
Structured Page Observation
↓
Repeat (max N steps)
```


---

## 🧠 Purpose

The goal of this project is to deeply understand:

- Tool-calling with LLMs
- Observation design for agents
- Planner vs executor separation
- Step-limited reasoning loops
- Deterministic + probabilistic system integration

No prebuilt agent frameworks were used. Everything was implemented manually to understand the internals.

---

## 🛠 Tech Stack

- Python  
- OpenAI Chat Completions API (tool calling)  
- Playwright (Chromium, sync mode)  
- uv (environment & dependency management)  

---

## 📂 Project Structure

```
WebPilot/
│
├── main.py        # CLI entry point
├── agent.py       # Agent loop + tool execution
├── browser.py     # Deterministic browser controller
├── tools.py       # Tool definitions exposed to LLM
├── prompts.py     # System prompt (if used)
│
.env                # OpenAI API key (not committed)
pyproject.toml
```

---

## ⚙️ Build From Source

```bash
# Clone the repository
git clone https://github.com/UdattaChowdhuryPE/WebPilot.git
cd WebPilot

# Install dependencies using uv
uv sync

# Install Playwright browsers
playwright install

# Add your OpenAI API key
OPENAI_API_KEY=your_api_key_here

Make sure .env is listed in .gitignore.
```

## ⚙️ Running the agent

```bash
uv run python WebPilot/main.py

# Example Prompt
Open https://news.ycombinator.com and tell me the top 5 posts.
```
