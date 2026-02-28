# team-agent-demo

A three-agent document analysis pipeline powered by Claude's **Tool Runner** (beta).

## What is Tool Runner?

Tool Runner is a beta feature in the Anthropic Python SDK that automatically handles the agentic loop. You define tools with `@beta_tool` decorators, and Claude decides which tools to call, executes them, and chains results — no manual loop needed.

## How the Agents Work Together

```
┌─────────────────────────────────────────────┐
│  Tool Runner receives prompt + 3 tools      │
├─────────────────────────────────────────────┤
│  Claude calls reader_tool(document)         │
│    → Extracts 5-7 key points               │
├─────────────────────────────────────────────┤
│  Claude calls analyzer_tool(key_points)     │
│    → Identifies themes, strengths, gaps     │
├─────────────────────────────────────────────┤
│  Claude calls reporter_tool(analysis)       │
│    → Writes professional report             │
├─────────────────────────────────────────────┤
│  Claude returns final report to user        │
└─────────────────────────────────────────────┘
```

Each tool internally makes its own Claude API call with a specialized system prompt, acting as an independent agent.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set your API key:
   ```bash
   cp .env.example .env
   # Edit .env with your actual key
   export ANTHROPIC_API_KEY=your-key-here
   ```

3. Run:
   ```bash
   python agent_team.py
   ```

## Files

| File | Description |
|------|-------------|
| `agent_team.py` | Main agent team with Tool Runner orchestration |
| `sample_documents.py` | Three sample documents for testing |
| `requirements.txt` | Python dependencies |
| `.env.example` | Template for API key |

## Example Output

```
Processing document: quantum_computing

============================================================
  DOCUMENT ANALYSIS AGENT TEAM
  Powered by Claude Tool Runner (Beta)
============================================================

[READER AGENT] Extracting key points...
[READER AGENT] Key points extracted.

[ANALYZER AGENT] Analyzing key points...
[ANALYZER AGENT] Analysis complete.

[REPORTER AGENT] Writing professional report...
[REPORTER AGENT] Report complete.

============================================================
  FINAL REPORT
============================================================
EXECUTIVE SUMMARY
...
KEY FINDINGS
...
RECOMMENDATIONS
...
```
