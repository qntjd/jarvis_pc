def match_rule_command(text: str):
    text = text.lower()

    if "vs code" in text or "vscode" in text:
        return {"action": "run_program", "target": "vscode"}

    if "크롬" in text or "chrome" in text:
        return {"action": "run_program", "target": "chrome"}

    if "cmd" in text or "명령 프롬프트" in text:
        return {"action": "run_program", "target": "cmd"}

    return None

