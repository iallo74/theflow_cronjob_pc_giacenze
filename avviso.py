"""
avviso.py
Mostra una finestra di avviso rossa per tutta la durata dell'operazione.
Si chiude automaticamente dopo 15 minuti.
Lanciare PRIMA di apri_due.py dall'Utilita' di pianificazione.
Non parte se il file di oggi esiste gia'.
"""
import tkinter as tk
import datetime
import os
import glob

CARTELLA = r"C:\Users\Utente\Documents\GIACENZE SITO"
DATA_OGGI = datetime.date.today().strftime("%Y-%m-%d")
NOME_FILE = f"giacenze {DATA_OGGI}.xlsx"
PERCORSO_FILE = os.path.join(CARTELLA, NOME_FILE)
DURATA_SECONDI = 15 * 60  # 15 minuti




LOG = r"C:\Automazioni\TheFlow\log_avviso.txt"

def scrivi_log(msg):
    with open(LOG, "a") as f:
        f.write(f"{datetime.datetime.now()} - {msg}\n")
scrivi_log(DURATA_SECONDI)


# Pulizia file vecchi (tutti i giacenze *.xlsx tranne quello di oggi)
for f in glob.glob(os.path.join(CARTELLA, "giacenze ????-??-??.xlsx")):
    if os.path.basename(f) != NOME_FILE:
        try:
            os.remove(f)
        except Exception:
            scrivi_log("Errore")
            pass

# Controllo: il file di oggi esiste gia'?
if os.path.exists(PERCORSO_FILE):
    exit(0)

root = tk.Tk()
root.title("OPERAZIONE IN CORSO")
root.configure(bg="#CC0000")
root.attributes("-topmost", True)
root.resizable(False, False)

larghezza, altezza = 700, 280
sw = root.winfo_screenwidth()
sh = root.winfo_screenheight()
x = (sw - larghezza) // 2
y = 0
# y = (sh - altezza) // 2
root.geometry(f"{larghezza}x{altezza}+{x}+{y}")

tk.Label(root, text="(!)", font=("Segoe UI", 48, "bold"),
         bg="#CC0000", fg="white").pack(pady=(20, 0))

tk.Label(root, text="NON TOCCARE IL PC!",
         font=("Segoe UI", 28, "bold"),
         bg="#CC0000", fg="white").pack(pady=(5, 0))

tk.Label(root,
         text="Esportazione giacenze in corso.\nNon spostare il mouse ne' premere tasti.",
         font=("Segoe UI", 13), bg="#CC0000", fg="#FFDDDD",
         justify="center").pack(pady=(8, 0))

root.after(DURATA_SECONDI * 1000, root.destroy)
root.update()
root.lower()
root.after(500, lambda: root.attributes("-topmost", True))
root.mainloop()