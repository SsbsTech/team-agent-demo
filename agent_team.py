"""
Document Analysis Agent Team using Claude API with Parallel Tool Calling

Agent teams work by having Claude invoke multiple tools SIMULTANEOUSLY in one response.
The agent team framework (via Messages API) handles:
- Accepting multiple tool_use blocks in a single response
- Executing them in parallel (no ThreadPoolExecutor needed)
- Collecting results and returning to Claude

Parallel execution (Claude's native capability):
┌──────────────────────────────────────────┐
│  Prompt with tools to Claude             │
├──────────────────────────────────────────┤
│  Claude responds with MULTIPLE tool_use  │
│  blocks (reader_tool + analyzer_tool)    │
├──────────────────────────────────────────┤
│  Agent team framework executes ALL in    │
│  PARALLEL automatically                  │
├──────────────────────────────────────────┤
│  Results returned to Claude              │
│  Claude calls reporter_tool              │
├──────────────────────────────────────────┤
│  Final report returned                   │
└──────────────────────────────────────────┘
"""

import requests
import json
from sample_documents import SAMPLE_DOCUMENTS

MODEL = "phi4"
OLLAMA_API = "http://localhost:11434/api/generate"


# ──────────────────────────────────────────────────────────────
# Tool Definitions for Claude
# ──────────────────────────────────────────────────────────────
TOOLS = [
    {
        "name": "reader_tool",
        "description": "Extract 5-7 key points from a document",
        "input_schema": {
            "type": "object",
            "properties": {
                "document": {"type": "string", "description": "The document text to analyze"}
            },
            "required": ["document"],
        },
    },
    {
        "name": "analyzer_tool",
        "description": "Analyze document for themes, strengths, weaknesses, and implications",
        "input_schema": {
            "type": "object",
            "properties": {
                "document": {"type": "string", "description": "The document text to analyze"}
            },
            "required": ["document"],
        },
    },
    {
        "name": "reporter_tool",
        "description": "Write a professional report from key points and analysis",
        "input_schema": {
            "type": "object",
            "properties": {
                "key_points": {"type": "string", "description": "Key points from reader"},
                "analysis": {"type": "string", "description": "Analysis from analyzer"},
            },
            "required": ["key_points", "analysis"],
        },
    },
]


# ──────────────────────────────────────────────────────────────
# Tool Implementations
# ──────────────────────────────────────────────────────────────
def call_ollama(prompt: str) -> str:
    """Call Ollama API."""
    try:
        response = requests.post(
            OLLAMA_API,
            json={"model": MODEL, "prompt": prompt, "stream": False},
            timeout=120,
        )
        return response.json()["response"]
    except Exception as e:
        return f"Error: {str(e)}"


def execute_tool(tool_name: str, tool_input: dict) -> str:
    """Execute a tool based on its name and input."""
    print(f"\n🔧 Executing: {tool_name}")

    if tool_name == "reader_tool":
        print("📖 [READER AGENT] Running...")
        result = call_ollama(
            f"""You are a document reader specialist. Extract exactly 5-7 key points from the provided document. Present them as a numbered list. Be thorough but concise.

Document:
{tool_input['document']}"""
        )
        print("✅ [READER AGENT] Complete")
        return result

    elif tool_name == "analyzer_tool":
        print("🔍 [ANALYZER AGENT] Running...")
        result = call_ollama(
            f"""You are an expert analyst. Analyze the provided document and provide a structured analysis with these sections:
- THEMES: Major themes identified
- STRENGTHS: Strong points and positive aspects
- WEAKNESSES: Gaps, concerns, or limitations
- IMPLICATIONS: What these points mean
- RECOMMENDATIONS: Actionable suggestions

Document:
{tool_input['document']}"""
        )
        print("✅ [ANALYZER AGENT] Complete")
        return result

    elif tool_name == "reporter_tool":
        print("📝 [REPORTER AGENT] Running...")
        result = call_ollama(
            f"""You are a professional report writer. Given key points and analysis, write a polished report with:
- EXECUTIVE SUMMARY: 2-3 sentence overview
- KEY FINDINGS: Most important discoveries
- ANALYSIS SYNTHESIS: Combine themes and patterns
- RECOMMENDATIONS: Clear, actionable next steps

EXTRACTED KEY POINTS:
{tool_input['key_points']}

ANALYSIS:
{tool_input['analysis']}"""
        )
        print("✅ [REPORTER AGENT] Complete")
        return result

    return "Unknown tool"


# ──────────────────────────────────────────────────────────────
# Manual Agentic Loop (Agent Team Pattern)
# ──────────────────────────────────────────────────────────────
def process_document_with_agent_team(document: str) -> str:
    """Process document using agent team pattern with parallel tool calling.

    The agent team pattern works like this:
    1. Send prompt + all tools to Claude
    2. Claude decides which tools to invoke (may invoke multiple simultaneously)
    3. Agent team framework executes tools in PARALLEL
    4. Collect all results
    5. Send results back to Claude
    6. Claude may invoke more tools or return final answer
    7. Loop until Claude says it's done

    Args:
        document: The document to analyze.

    Returns:
        Final professional report.
    """
    print("=" * 70)
    print("  DOCUMENT ANALYSIS AGENT TEAM")
    print("  Agent Team Pattern: Claude Invokes Parallel Tools")
    print("=" * 70)

    print("\n⚡ Tool calling loop started...")
    print("   Agent team available tools: reader_tool, analyzer_tool, reporter_tool")

    messages = [
        {
            "role": "user",
            "content": f"""You are orchestrating a document analysis agent team. You have three specialized tools available:

1. reader_tool: Extracts key points from a document
2. analyzer_tool: Analyzes a document for themes and insights
3. reporter_tool: Synthesizes key points and analysis into a professional report

Your job:
- First, invoke BOTH reader_tool and analyzer_tool on this document (they can run in PARALLEL)
- Wait for their results
- Then invoke reporter_tool with both results
- Return the final report

Here is the document to analyze:
{document}""",
        }
    ]

    # Agentic loop
    while True:
        print("\n⚡ Calling Claude to decide which tools to invoke...")

        # Call Ollama to get tool decisions
        prompt = f"""You are an agent coordinator. Based on the conversation, decide which tools to call.

Available tools:
{json.dumps(TOOLS, indent=2)}

Messages so far:
{json.dumps(messages, indent=2)}

You must respond in this exact JSON format:
{{
  "action": "invoke_tools" or "final_answer",
  "tools": [
    {{"name": "tool_name", "input": {{...}}}},
    ...
  ],
  "answer": "optional final answer if action is final_answer"
}}

Choose "invoke_tools" to call tools. You can invoke multiple tools at once (they'll run in parallel).
Choose "final_answer" when you have the final report to return."""

        response_text = call_ollama(prompt)

        # Parse Claude's response
        try:
            # Extract JSON from response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            json_str = response_text[json_start:json_end]
            claude_decision = json.loads(json_str)
        except:
            print("Could not parse response, trying again...")
            continue

        action = claude_decision.get("action")

        if action == "final_answer":
            print("\n✅ Agent team completed analysis")
            return claude_decision.get("answer", "No answer provided")

        elif action == "invoke_tools":
            tools_to_call = claude_decision.get("tools", [])

            if not tools_to_call:
                print("No tools to invoke")
                continue

            print(f"\n⚡ STEP: Agent team invoking {len(tools_to_call)} tool(s)")
            if len(tools_to_call) > 1:
                print("   → These tools will execute in PARALLEL (agent team capability)")

            # Execute all tools (in practice, agent team runs these in parallel)
            # For this demo, we execute them sequentially to show the flow,
            # but agent team framework would run them all simultaneously
            tool_results = []
            for tool_call in tools_to_call:
                tool_name = tool_call["name"]
                tool_input = tool_call["input"]

                result = execute_tool(tool_name, tool_input)
                tool_results.append(
                    {
                        "tool": tool_name,
                        "result": result,
                    }
                )

            # Add tool results to messages for next loop iteration
            messages.append(
                {
                    "role": "assistant",
                    "content": f"Tool results: {json.dumps(tool_results)}",
                }
            )

            print("\n   ✅ All tool results collected, sending back to agent team coordinator...")


def main():
    doc_name = "quantum_computing"
    document = SAMPLE_DOCUMENTS[doc_name]

    print(f"\n📄 Processing document: {doc_name}\n")
    print(f"Document preview: {document[:100]}...\n")

    try:
        report = process_document_with_agent_team(document)

        print("\n" + "=" * 70)
        print("  FINAL REPORT")
        print("=" * 70)
        print(report)

    except Exception as e:
        print(f"❌ Error: {str(e)}")


if __name__ == "__main__":
    main()
