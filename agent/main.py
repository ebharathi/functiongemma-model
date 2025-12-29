import json
from llama_cpp import Llama
from tools import TOOLS, TOOL_SCHEMAS
from parser import parse_function_call

MODEL_PATH = "models/functiongemma-270m-it-BF16.gguf"

# Load the model
llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=32768,
    n_threads=0,
    verbose=False,
)
    
print("Enter 'exit' to quit.")

# ————— Main Chat Loop —————
while True:
    user_input = input("You: ").strip()
    if user_input.lower() in {"exit", "quit"}:
        break
    if not user_input:
        continue

    # Build the conversation messages
    messages = [
        {
            "role": "developer",
           "content": (
                "You have access to the following functions. When the user asks something that requires these functions, "
                "respond with a JSON function call in the format {\"name\":\"function_name\",\"arguments\":{}}.\n\n"
                f"Available functions: {json.dumps(TOOL_SCHEMAS)}"
            )
        },
        {"role": "user", "content": "What time is it?"},
        {"role": "assistant", "content": '{"name":"get_current_datetime","arguments":{}}'},
        {"role": "user", "content": user_input},
        {"role": "user", "content": user_input},
    ]
    print(messages)
    # Ask model to generate the next output
    resp = llm.create_chat_completion(
        messages=messages,
        max_tokens=512,
        temperature=0.2,
    )

    raw_output = resp["choices"][0]["message"]["content"] or ""
    raw_output = raw_output.strip()
    print(f"[Raw Model Output] {raw_output}")

    # Try to parse a call instruction from the model output
    call = parse_function_call(raw_output)

    if call:
        func_name = call["name"]
        func_args = call.get("arguments", {})
        print(f"[Detected Function Call] {func_name} with {func_args}")

        if func_name in TOOLS:
            result = TOOLS[func_name](**func_args)
        else:
            result = {"error": f"unknown function {func_name}"}

        print(f"[Tool Result] {result}")

        # Feed the tool result back to the model for final natural language answer
        followup = [
            {
                "role": "developer",
                "content": "Use the function result below to answer the user question.",
            },
            {"role": "user", "content": user_input},
            {
                "role": "tool",
                "name": func_name,
                "content": json.dumps(result),
            },
        ]
        resp2 = llm.create_chat_completion(
            messages=followup,
            max_tokens=256,
            temperature=0.2,
        )
        final_text = resp2["choices"][0]["message"]["content"] or ""
        print("Assistant:", final_text.strip())
    else:
        # If no structured call, treat as plain text response
        print("Assistant:", raw_output)
