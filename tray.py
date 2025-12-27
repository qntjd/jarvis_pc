from PIL import Image
import pystray
from pystray import MenuItem as item
import sys

def start_tray(on_quit):
    image = Image.open("assets/jarvis.png")  # ← png로 변경

    def quit_app(icon, _):
        icon.stop()
        on_quit()
        sys.exit()

    menu = (
        item("종료", quit_app),
    )

    icon = pystray.Icon("Jarvis", image, "Jarvis PC Assistant", menu)
    icon.run()
