<<<<<<< HEAD
# Local AI Research & Data Analysis Agent

A tool-using AI agent built **from scratch in Python** — no LangChain, no framework — running entirely
on a local, free, open-source LLM (Llama 3.1 via Ollama). Built to understand and demonstrate the core
mechanics behind how AI agents actually work under the hood.

## What it does

Given a natural-language question, the agent decides for itself whether it needs a tool to answer
accurately, calls the correct tool, and turns the result into a clear, human-readable response.

**Example:**
```
Input: "Analyze these exam scores: 78, 85, 92, 60, 74, 88, 95, 69"

Agent: [calls analyze_numbers tool internally]
Output: "The mean score is 80.12... standard deviation is 12.06, indicating moderate variation..."
```

Currently supports two tools:
- `calculator` — evaluates math expressions accurately (LLMs are unreliable at arithmetic on their own)
- `analyze_numbers` — computes real statistics (mean, median, min, max, std dev) using pandas

## Why this project (the core idea)

Most "AI chatbots" only answer from memorized patterns — they can't reliably do math or analyze real
data. An **agent** solves this by pausing mid-response, calling a real tool (a real Python function) to
get an accurate result, then using that result to write its final answer.

This project implements that full loop manually to understand it at a mechanical level, rather than
relying on a framework to hide the details:

```
User question
    → Model decides: "answer directly" OR "I need a tool"
    → If a tool is needed: Python actually executes the real function
    → The real result is sent back to the model
    → Model uses that real result to write a final, accurate answer
```

## Tech stack

- **Python**
- **Ollama** — runs the LLM (Llama 3.1) fully locally, no API key or cost
- **pandas** — real statistical computation for the data-analysis tool

## Key engineering challenge solved

Local/smaller LLMs don't always format tool-call arguments exactly as specified (e.g. sending a list
of numbers as a string like `"[78, 85, 92]"` instead of an actual array). The agent includes defensive
input normalization to handle this — a realistic problem in any production agent system, not just a
toy demo.

## How to run it

1. Install [Ollama](https://ollama.com) and pull the model:
   ```
   ollama pull llama3.1
   ```
2. Install Python dependencies:
   ```
   pip install ollama pandas
   ```
3. Run the agent:
   ```
   python agent.py
   ```

## What I learned building this

- How LLM "tool calling" actually works at the message level (not just as an API feature)
- Why agents need a request → execute → respond loop, and why the model never executes code itself
- How to defensively validate LLM outputs, since even structured tool calls aren't always reliably formatted
- The tradeoffs between local, free models (Ollama) and cloud models (Claude/GPT) for agent reliability

## Roadmap / Next steps

- [ ] Multi-turn loop supporting more complex, multi-step questions
- [ ] Web search tool for live information retrieval
- [ ] CSV file upload + analysis tool
- [ ] Rebuild using LangGraph to compare framework vs. from-scratch approach
=======
# local-research-agent
>>>>>>> 6ad8140ebd6d6b54a942af14fd66286950b64e33
