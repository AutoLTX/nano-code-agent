import subprocess

RUN_BASH_SCHEMA = {
    "type": "function",
    "function": {
        "name": "run_bash",
        "description": "List non-hidden entries in the current directory. Only ls is supported.",
        "parameters": {
            "type": "object",
            "properties": {"command": {"type": "string", "enum": ["ls"]}},
            "required": ["command"],
            "additionalProperties": False,
        },
    },
}


def run_bash(command: str) -> str:
    if command != "ls":
        return "Error: only ls is supported."

    # Never pass model-generated text to a shell.
    result = subprocess.run(["/bin/ls"], capture_output=True, text=True, env={})
    if result.returncode:
        return f"Error: ls exited with status {result.returncode}."
    return result.stdout or "(no visible entries)"
