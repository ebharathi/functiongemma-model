import re

# ————— Helper: Parse Gemma's XML function call format —————
def parse_function_call(text: str):
    """
    Parse Gemma's XML format: <start_function_call>call{"function_name"}
    """
    text = text.strip()
    
    # Match the format: <start_function_call>call{"function_name"}
    pattern = r'<start_function_call>call\{"([^"]+)"\}'
    match = re.search(pattern, text)
    
    if match:
        func_name = match.group(1)
        return {"name": func_name, "arguments": {}}
    
    return None

