# tools.py
from langchain.tools import tool

@tool
def get_current_temperature(location: str) -> str:
    """Return current temperature (demo)."""
    return f"The current temperature in {location} is 18°C."
