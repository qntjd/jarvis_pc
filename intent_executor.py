from actions.program_control import run_program

def execute_intent(intent: str, intent_map: dict):
    if intent == "unknown":
        return "❓ 이해하지 못한 명령입니다."

    programs = intent_map.get(intent)

    if not programs:
        return f"❌ 알 수 없는 intent: {intent}"

    results = []
    for program in programs:
        results.append(run_program(program))

    return "\n".join(results)
