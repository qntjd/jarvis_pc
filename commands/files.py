import os

SEARCH_ROOT = "C:/Users"

def find_file(text: str) -> str:
    keyword = text.replace("파일", "").replace("찾아", "").strip()

    for root, _, files in os.walk(SEARCH_ROOT):
        for file in files:
            if keyword.lower() in file.lower():
                return f"📄 파일 발견: {os.path.join(root, file)}"

    return "❌ 파일을 찾지 못했습니다."
