import pyttsx3

engine = pyttsx3.init()

# 한국어 음성 설정 (환경에 따라 자동 선택)
voices = engine.getProperty("voices")
for voice in voices:
    if "korean" in voice.name.lower() or "ko" in voice.id.lower():
        engine.setProperty("voice", voice.id)
        break

engine.setProperty("rate", 180)  # 말하는 속도

def speak(text: str):
    engine.say(text)
    engine.runAndWait()
