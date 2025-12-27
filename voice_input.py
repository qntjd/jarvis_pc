import speech_recognition as sr

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 듣는 중...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language="ko-KR")
        print(f"🗣️ 인식됨: {text}")
        return text
    except sr.UnknownValueError:
        return None
    except sr.RequestError as e:
        return f"STT 오류: {e}"
