"""
cancella_oggi.py
Cancella il file delle giacenze di oggi se esiste.
Utile per forzare una nuova esportazione.
"""
import datetime
import os

CARTELLA = r"C:\Users\Utente\Documents\GIACENZE SITO"
DATA_OGGI = datetime.date.today().strftime("%Y-%m-%d")
NOME_FILE = f"giacenze {DATA_OGGI}.xlsx"
PERCORSO_FILE = os.path.join(CARTELLA, NOME_FILE)

if os.path.exists(PERCORSO_FILE):
    os.remove(PERCORSO_FILE)
    print(f"File cancellato: {PERCORSO_FILE}")
else:
    print(f"File non trovato: {PERCORSO_FILE}")

input("Premi INVIO per chiudere...")
