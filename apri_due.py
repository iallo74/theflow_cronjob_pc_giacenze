"""
apri_due.py
Apre la finestra Due massimizzata e la porta in primo piano.
Viene lanciato dall'Utilita' di pianificazione 1 minuto prima di giacenze.ahk.
Non parte se il file di oggi esiste gia'.
"""
import win32gui
import win32con
import ctypes
import datetime
import os
import time

CARTELLA = r"C:\Users\Utente\Documents\GIACENZE SITO"
DATA_OGGI = datetime.date.today().strftime("%Y-%m-%d")
NOME_FILE = f"giacenze {DATA_OGGI}.xlsx"
PERCORSO_FILE = os.path.join(CARTELLA, NOME_FILE)

WM_SYSCOMMAND = 0x0112
SC_RESTORE  = 0xF120
SC_MAXIMIZE = 0xF030

# Controllo: il file di oggi esiste gia'?
if os.path.exists(PERCORSO_FILE):
    exit(0)

hwnd_target = None

def enum_cb(hwnd, _):
    global hwnd_target
    if win32gui.IsWindow(hwnd):
        titolo = win32gui.GetWindowText(hwnd)
        if titolo.strip().startswith("Due -"):
            hwnd_target = hwnd

win32gui.EnumWindows(enum_cb, None)

if hwnd_target:
    win32gui.SendMessage(hwnd_target, WM_SYSCOMMAND, SC_RESTORE, 0)
    time.sleep(1)
    win32gui.SendMessage(hwnd_target, WM_SYSCOMMAND, SC_MAXIMIZE, 0)
    time.sleep(1)

    ALT = 0x12
    ctypes.windll.user32.keybd_event(ALT, 0, 0, 0)
    time.sleep(0.05)
    ctypes.windll.user32.SetForegroundWindow(hwnd_target)
    ctypes.windll.user32.keybd_event(ALT, 0, 2, 0)
    time.sleep(2)