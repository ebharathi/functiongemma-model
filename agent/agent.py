import json
from langchain_core.messages import SystemMessage, HumanMessage
from llm import llm
from tools import get_current_temperature

TOOLS = {
    "get_current_temperature": get_current_temperature
}

SYSTEM_PROMPT = """
You are a FUNCTION CALLING MODEL.

You MUST decide whether to call a function.

Available function:
get_current_temperature(location: string)

DECISION RULES:
- If the user asks about temperature, weather, hot, cold, or climate of a place:
  → You MUST call the function.
- If the user does NOT need a function:
  → Respond with normal text.

FUNCTION CALL FORMAT (STRICT):
When calling a function, respond with ONLY valid JSON.
Do NOT add text before or after JSON.

JSON SCHEMA:
{
  "tool": "get_current_temperature",
  "arguments": {
    "location": "<city name>"
  }
}

IMPORTANT:
- Do NOT apologize
- Do NOT refuse
- Do NOT explain your capabilities
- Choose exactly ONE action
"""

def run_agent(user_input: str) -> str:
    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_input),
    ]

    response = llm.invoke(messages).content.strip()

    # Try parsing JSON to detect tool call
    try:
        data = json.loads(response)
        tool_name = data.get("tool")
        args = data.get("arguments", {})

        if tool_name and tool_name in TOOLS:
            # Properly invoke the StructuredTool with arguments
            tool_result = TOOLS[tool_name].invoke(args)

            # Send tool result back to LLM for natural language response
            followup = [
                SystemMessage(content="Explain the tool result to the user clearly."),
                HumanMessage(content=tool_result),
            ]

            return llm.invoke(followup).content.strip()

    except json.JSONDecodeError:
        # Response is not JSON, return as-is (normal text response)
        pass

    return response
