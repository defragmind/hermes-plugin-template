"""Tool handlers — the code that runs when the LLM calls each tool.

CRITICAL: Handler signature MUST be:
    def handler(args: dict, **kwargs) -> dict

Where:
  - args: positional — the parsed tool parameters from the LLM (REQUIRED, not optional)
  - **kwargs: session context injected by hermes dispatcher (task_id, etc.)

The hermes dispatcher calls: entry.handler(args, **kwargs)
Omitting the positional 'args' param causes:
    TypeError: handler() takes 0 positional arguments but 1 was given

Omitting **kwargs causes:
    TypeError: handler() got an unexpected keyword argument 'task_id'
"""

from datetime import datetime, timezone


def echo(args: dict, **kwargs) -> dict:
    """Echo back the provided message.

    args comes from the LLM: {"message": "hello"}
    kwargs comes from hermes: {"task_id": "...", ...}
    """
    message = args.get("message", "")
    if not message:
        return {"error": "No message provided"}
    return {"echo": message}


def ping(args: dict, **kwargs) -> dict:
    """Health check — returns pong with timestamp."""
    return {
        "pong": True,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "session_context": {k: v for k, v in kwargs.items() if not k.startswith("_")},
    }
