"""Example plugin — registration and hooks.

This is the entry point. hermes calls register(ctx) once at startup.
ctx provides:
  - register_tool(name, toolset, schema, handler, check_fn=None)
  - register_hook(event_name, callback)
  - register_cli_command(name, description, handler)  # optional
"""

import logging

from . import schemas, tools

logger = logging.getLogger(__name__)


# ------------------------------------------------------------------
# Hooks (optional)
# ------------------------------------------------------------------

def _on_post_tool_call(tool_name: str, args: dict, result: str, task_id: str, **kwargs):
    """Fires after EVERY tool call — not just ours.

    Note: hooks also must accept positional args + **kwargs.
    Hook callbacks are fire-and-forget; return values are ignored.
    """
    logger.debug("[example-plugin] Tool called: %s in session %s", tool_name, task_id)


# ------------------------------------------------------------------
# Registration
# ------------------------------------------------------------------

def register(ctx):
    """Called once at hermes startup.

    If this function crashes, the plugin is disabled but hermes continues.
    """
    ctx.register_tool(
        name="echo",
        toolset="example",
        schema=schemas.ECHO,
        handler=tools.echo,
    )

    ctx.register_tool(
        name="ping",
        toolset="example",
        schema=schemas.PING,
        handler=tools.ping,
    )

    ctx.register_hook("post_tool_call", _on_post_tool_call)
