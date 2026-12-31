from .run_bash import RUN_BASH_SCHEMA, run_bash

TOOLS = [RUN_BASH_SCHEMA]
TOOL_HANDLERS = {RUN_BASH_SCHEMA["function"]["name"]: run_bash}
