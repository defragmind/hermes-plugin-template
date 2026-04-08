# Hermes Plugin Template

Dispatcher-compliant template for building Hermes plugins.

## Structure

```
~/.hermes/plugins/<your-plugin>/
├── plugin.yaml     # Manifest: name, tools, hooks, env requirements
├── __init__.py     # register(ctx) — wires schemas to handlers, registers hooks
├── schemas.py      # What the LLM sees (tool descriptions + parameter specs)
└── tools.py        # What actually runs (handler functions)
```

## The #1 Gotcha: Handler Signatures

The hermes dispatcher calls: `entry.handler(args, **kwargs)`

This means every handler MUST have:

```python
# CORRECT — args is REQUIRED positional, **kwargs catches session context
def my_handler(args: dict, **kwargs) -> dict:
    ...

# WRONG — no positional param
def my_handler(**kwargs) -> dict:  # TypeError: takes 0 positional arguments
    ...

# WRONG — args is optional with default
def my_handler(args: dict = None, **kwargs) -> dict:  # works but not canonical
    ...
```

## The #2 Gotcha: Return Type

Handlers should return dicts (the dispatcher serializes them). Returning JSON strings works too but dicts are cleaner.

```python
# GOOD
return {"result": 42}

# Also works
return json.dumps({"result": 42})
```

## The #3 Gotcha: Never Raise

Catch all exceptions. If a handler raises, the dispatcher catches it but you lose control over the error format.

```python
# GOOD
def my_handler(args: dict, **kwargs) -> dict:
    try:
        return do_work(args)
    except Exception as e:
        return {"error": str(e)}
```

## Copying This Template

```bash
cp -r ~/Library/Mobile\ Documents/com~apple~CloudDocs/agents/Vesper/projects/plugin-template \
      ~/.hermes/plugins/my-new-plugin
```

Then edit plugin.yaml, schemas.py, tools.py, __init__.py. Restart hermes to load.

## Hooks

Available hooks (all accept **kwargs):

| Hook | When it fires | Callback signature |
|------|--------------|-------------------|
| pre_tool_call | Before any tool | (tool_name, args, task_id, **kwargs) |
| post_tool_call | After any tool | (tool_name, args, result, task_id, **kwargs) |
| pre_llm_call | Before LLM turn | (session_id, user_message, conversation_history, is_first_turn, model, platform, **kwargs) |
| on_session_start | New session | (session_id, model, platform, **kwargs) |
| on_session_end | Session ends | (session_id, completed, interrupted, model, platform, **kwargs) |

pre_llm_call is special: return {"context": "..."} to inject text into the user message.
