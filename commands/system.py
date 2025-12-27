import os
import psutil
import subprocess

def system_status() -> str:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    return f"🖥️ CPU 사용률: {cpu}% | 메모리 사용률: {memory}%"

def shutdown_pc() -> str:
    return "⚠️ 이 명령은 아직 비활성화되어 있습니다."

def open_task_manager() -> str:
    subprocess.Popen("taskmgr", shell=True)
    return "📊 작업 관리자 실행"