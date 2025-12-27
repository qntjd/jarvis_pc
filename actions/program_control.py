import os

PROGRAM_PATHS = {
    "vscode": r"C:\Users\quiop\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "cmd": r"C:\Windows\System32\cmd.exe",
}

def run_program(name: str):
    path = PROGRAM_PATHS.get(name)

    if not path:
        return f"❌ 등록되지 않은 프로그램입니다: {name}"

    if not os.path.exists(path):
        return f"❌ 파일을 찾지 못했습니다: {path}"

    os.startfile(path)
    return f"✅ {name} 실행 완료"
