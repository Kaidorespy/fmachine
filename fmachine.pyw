"""
F Machine - F keys for f-bombs
The classiest profanity automation tool ever built.
"""

import json
import os
import threading
from pathlib import Path
import keyboard
import pyperclip
import pystray
from PIL import Image, ImageDraw, ImageFont

CONFIG_FILE = Path.home() / "fmachine.json"

# Defaults (F11 reserved for civilized use)
DEFAULT_FKEYS = {
    'f1': "fuck",
    'f2': "shit",
    'f3': "goddammit",
    'f4': "what the fuck",
    'f5': "are you fucking kidding me",
    'f6': "for fuck's sake",
    'f7': "fucking hell",
    'f8': "oh fuck off",
    'f9': "jesus fucking christ",
    'f10': "fuck this shit",
    # f11 reserved
    'f12': "I am mass-producing profanity with a custom automation tool and I'm not sorry",
}

def load_config():
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    # Create default config
    config = {'keys': DEFAULT_FKEYS, 'mode': 'clipboard'}
    save_config(config)
    return config

def save_config(config):
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)

def create_icon():
    """Create a tasteful icon."""
    size = 64
    img = Image.new('RGB', (size, size), '#1a1a2e')
    draw = ImageDraw.Draw(img)

    # Big F in cyan
    try:
        font = ImageFont.truetype("consola.ttf", 48)
    except:
        font = ImageFont.load_default()

    draw.text((size//2, size//2), "F", fill='#00d9ff', font=font, anchor='mm')
    return img

class FMachine:
    def __init__(self):
        self.icon = None
        self.config = load_config()
        self.setup_hotkeys()
        mode = self.config.get('mode', 'clipboard')
        print(f"F Machine running ({mode} mode). F1-F10, F12 for expressions. F11 reserved.")
        print(f"Config: {CONFIG_FILE}")

    def setup_hotkeys(self):
        """Hook the F keys."""
        fkeys = self.config.get('keys', DEFAULT_FKEYS)
        for fkey, phrase in fkeys.items():
            keyboard.add_hotkey(fkey, lambda p=phrase: self.express(p), suppress=True)

    def express(self, phrase):
        """Express the phrase via configured mode."""
        mode = self.config.get('mode', 'clipboard')
        if mode == 'type':
            keyboard.write(phrase)
        else:  # clipboard
            pyperclip.copy(phrase)
        print(f"Expressed ({mode}): {phrase}")

    def run_tray(self):
        """Run system tray icon."""
        menu = pystray.Menu(
            pystray.MenuItem("F Machine", None, enabled=False),
            pystray.MenuItem("F1-F10, F12: profanity", None, enabled=False),
            pystray.MenuItem("F11: reserved", None, enabled=False),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Quit", self.quit_app),
        )

        self.icon = pystray.Icon("fmachine", create_icon(), "F Machine", menu)
        self.icon.run()

    def quit_app(self, icon=None, item=None):
        keyboard.unhook_all()
        if self.icon:
            self.icon.stop()
        os._exit(0)

    def run(self):
        self.run_tray()

if __name__ == "__main__":
    app = FMachine()
    app.run()
