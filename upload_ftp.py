"""
upload_ftp.py
Carica il file delle giacenze sul server FTP.
Viene lanciato da giacenze.ahk al termine dell'esportazione.
"""
import ftplib
import datetime
import os
import sys

CARTELLA_DESTINAZIONE = r"C:\Users\Utente\Documents\GIACENZE SITO"
DATA_OGGI = datetime.date.today().strftime("%Y-%m-%d")
NOME_FILE = f"giacenze {DATA_OGGI}.xlsx"
PERCORSO_FILE = os.path.join(CARTELLA_DESTINAZIONE, NOME_FILE)

# --- FTP: inserisci le tue credenziali ---
FTP_HOST     = "theflow.bike"
FTP_USER     = "theflowbikesql"
FTP_PASSWORD = "TheFlow2016!"
FTP_CARTELLA = "/httpdocs/__byoffice/_backups/"

LOG = r"C:\Automazioni\TheFlow\log_ftp.txt"

def scrivi_log(msg):
    with open(LOG, "a") as f:
        f.write(f"{datetime.datetime.now()} - {msg}\n")

scrivi_log("Avvio upload FTP")
scrivi_log(f"File cercato: {PERCORSO_FILE}")

if not os.path.exists(PERCORSO_FILE):
    scrivi_log("ERRORE: file non trovato!")
    sys.exit(1)

scrivi_log(f"File trovato: {os.path.getsize(PERCORSO_FILE)} byte")

try:
    with ftplib.FTP(FTP_HOST, timeout=30) as ftp:
        ftp.login(FTP_USER, FTP_PASSWORD)
        if FTP_CARTELLA and FTP_CARTELLA not in ("/", ""):
            ftp.cwd(FTP_CARTELLA)
        with open(PERCORSO_FILE, "rb") as f:
            ftp.storbinary(f"STOR {NOME_FILE}", f)
        scrivi_log("Upload completato!")

except ftplib.all_errors as e:
    scrivi_log(f"ERRORE FTP: {e}")
    sys.exit(1)