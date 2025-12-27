import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gemma:2b"

PROMPT = """
너는 PC 비서다.
사용자 명령을 intent 하나로 분류하라.

가능한 intent:
- prepare_dev_env
- open_vscode
- open_chrome

반드시 JSON 형식으로만 응답하라.
예시:
{"intent":"prepare_dev_env"}
"""

def analyze_command(text: str):
    payload = {
        "model": MODEL,
        "prompt": PROMPT + "\n사용자 명령: " + text,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    data = response.json()

    # 🔒 방어 코드 (핵심)
    if "response" not in data:
        print("🧠 OLLAMA RAW JSON:", data)
        return {"intent": "unknown"}

    try:
        return json.loads(data["response"])
    except json.JSONDecodeError:
        print("❌ JSON 파싱 실패:", data["response"])
        return {"intent": "unknown"}
