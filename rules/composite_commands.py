COMPOSITE_COMMANDS = {
    "개발 환경": [
        {"action": "run_program", "target": "vscode"},
        {"action": "run_program", "target": "chrome"},
        {"action": "run_program", "target": "cmd"},
    ],
}

def match_composite_command(text: str):
    text = text.lower()

    for key, actions in COMPOSITE_COMMANDS.items():
        if key in text:
            return actions

    return None
