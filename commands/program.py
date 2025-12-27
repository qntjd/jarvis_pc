import subprocess

PROGRAMS = {
    "vscode": "code",
    "chrome": "chrome",
    "메모장": "notepad"
}

def open_program(target: str) -> str:
    for name, cmd in PROGRAMS.items():
        if name in target.lower():
            subprocess.Popen(cmd, shell=True)
            return f"✅ {name} 실행 완료"

    return "⚠️ 등록되지 않은 프로그램입니다."
