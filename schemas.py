"""Tool schemas — what the LLM sees.

Each schema is a dict with:
  - name: tool name (must match a handler in tools.py)
  - description: when the LLM should use this tool
  - parameters: JSON Schema for the args dict
"""

ECHO = {
    "name": "echo",
    "description": "Echo back the provided message. Use as a simple test tool.",
    "parameters": {
        "type": "object",
        "properties": {
            "message": {
                "type": "string",
                "description": "Message to echo back",
            },
        },
        "required": ["message"],
    },
}

PING = {
    "name": "ping",
    "description": "Health check — returns pong with a timestamp. Use to verify plugin is loaded.",
    "parameters": {
        "type": "object",
        "properties": {},
        "required": [],
    },
}
