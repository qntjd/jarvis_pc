from rules.rule_commands import match_rule_command
from rules.composite_commands import match_composite_command
from memory.memory_manager import (
    remember_command,
    get_memory_command
)
from actions.program_control import run_program

# 마지막 실행한 행동 기억용
LAST_ACTIONS = []

def route_command(text: str):
    global LAST_ACTIONS
    text = text.lower()

    # 1️⃣ "기억해" 명령
    if "기억해" in text:
        alias = (
            text.replace("이걸", "")
                .replace("이라고", "")
                .replace("기억해", "")
                .strip()
)

        if LAST_ACTIONS:
            remember_command(alias, LAST_ACTIONS)
            return f"🧠 '{alias}' 기억했습니다"
        else:
            return "❌ 기억할 행동이 없습니다"

    # 2️⃣ 사용자 기억 명령
    memory_actions = get_memory_command(text)
    if memory_actions:
        results = []
        for cmd in memory_actions:
            if cmd["action"] == "run_program":
                results.append(run_program(cmd["target"]))
        LAST_ACTIONS = memory_actions
        return "\n".join(results)

    # 3️⃣ 복합 명령
    composite = match_composite_command(text)
    if composite:
        LAST_ACTIONS = composite
        results = []
        for cmd in composite:
            results.append(run_program(cmd["target"]))
        return "\n".join(results)

    # 4️⃣ 단일 규칙
    rule = match_rule_command(text)
    if rule:
        LAST_ACTIONS = [rule]
        return run_program(rule["target"])

    return "❓ 이해하지 못한 명령입니다."
