"""Computer control wale commands: apps, volume, screenshot, battery, time, lock."""
import os
import ctypes
import logging
import subprocess
from datetime import datetime

import psutil
import pyautogui

import config
from speech import reply


# ---- Apps kholna ----
OPEN_WORDS = ["open", "kholo", "start", "chalao", "launch"]


def open_app(command, lang):
    words = command.split()
    if not any(w in OPEN_WORDS for w in words):
        return False

    for name, program in config.APPS.items():
        if name in command:
            try:
                subprocess.Popen(program, shell=True)
                reply("opening", lang, name)
            except Exception as e:
                logging.error(f"App open error: {e}")
                reply("app_failed", lang, name)
            return True
    return False   # app list mein nahi hai, shayad website hai


# ---- Volume ----
UP_WORDS = ["up", "increase", "badhao", "zyada", "jyada", "tez"]
DOWN_WORDS = ["down", "decrease", "kam", "ghatao", "dheere"]


def control_volume(command, lang):
    words = command.split()
    if "mute" in words:
        pyautogui.press("volumemute")
        reply("volume_mute", lang)
        return True

    if "volume" not in words and "awaaz" not in words and "awaz" not in words:
        return False

    if any(w in words for w in UP_WORDS):
        pyautogui.press("volumeup", presses=5)
        reply("volume_up", lang)
    elif any(w in words for w in DOWN_WORDS):
        pyautogui.press("volumedown", presses=5)
        reply("volume_down", lang)
    else:
        return False
    return True


# ---- Screenshot ----
def take_screenshot(command, lang):
    if "screenshot" not in command:
        return False

    folder = os.path.join(os.path.expanduser("~"), "Pictures", "Jarvis")
    os.makedirs(folder, exist_ok=True)
    filename = datetime.now().strftime("screenshot_%Y%m%d_%H%M%S.png")
    pyautogui.screenshot(os.path.join(folder, filename))
    reply("screenshot", lang)
    return True


# ---- Battery ----
def battery_status(command, lang):
    if "battery" not in command:
        return False

    battery = psutil.sensors_battery()
    if battery is None:            # desktop PC mein battery nahi hoti
        reply("no_battery", lang)
        return True

    charging = config.RESPONSES["charging"][lang] if battery.power_plugged else ""
    reply("battery", lang, int(battery.percent), charging)
    return True


# ---- Time ----
TIME_WORDS = ["time", "samay", "baje", "baj"]


def tell_time(command, lang):
    if not any(w in command.split() for w in TIME_WORDS):
        return False
    reply("time", lang, datetime.now().strftime("%I:%M %p"))
    return True


# ---- Lock ----
def lock_computer(command, lang):
    if "lock" not in command.split():
        return False
    reply("locking", lang)
    ctypes.windll.user32.LockWorkStation()
    return True


# Ye list commands.py mein use hoti hai
SYSTEM_HANDLERS = [open_app, control_volume, take_screenshot,
                   battery_status, tell_time, lock_computer]