import threading
import time

from command_router import route_command
from tray import start_tray
from wake_word import listen_for_wake_word
from voice_input import listen

running = True

def jarvis_loop():
    global running
    while running:
        print("🎤 웨이크 워드 대기 중...")
        listen_for_wake_word()

        if not running:
            break

        print("🧠 명령 듣는 중...")
        command = listen()

        if command:
            print("📥 인식된 명령:", command)
            result = route_command(command)
            print("📤 결과:", result)

def stop():
    global running
    running = False

def main():
    t = threading.Thread(target=jarvis_loop, daemon=True)
    t.start()

    start_tray(stop)  # 트레이에서 종료 시 stop() 호출

if __name__ == "__main__":
    main()
