; giacenze.ahk - AutoHotkey v2
; Esegue tutta la sequenza di click su Due per esportare le giacenze

CoordMode("Mouse", "Screen")

; ============================================================
; CONTROLLO 1: il file di oggi esiste gia'?
; ============================================================
DataOggi := FormatTime(, "yyyy-MM-dd")
NomeFile := "C:\Users\Utente\Documents\GIACENZE SITO\giacenze " . DataOggi . ".xlsx"

if FileExist(NomeFile) {
    ExitApp()
}

; ============================================================
; SEQUENZA
; ============================================================


CoordMode("Mouse", "Screen")

; Aspetta 3 secondi per sicurezza
Sleep(3000)

; 1) Click su MAGAZZINO
Click(489, 43)
Sleep(1500)

; 2) Click su icona Giacenze di magazzino
Click(119, 85)
Sleep(1000)

; 3) Click su voce Giacenze magazzino nel dropdown
Click(126, 147)
Sleep(2000)

; 4) Click su Ricerca
Click(176, 484)
Sleep(5000)

; 5) Click su Esporta giacenze in Excel
Click(100, 548)
Sleep(3000)

; 6) Conferma primo dialogo Si
Send("{Enter}")
Sleep(3000)

; 7) Conferma secondo dialogo Si
Send("{Enter}")

; 8) Aspetta che Excel si apra (max 3 minuti)
Loop 36
{
    if WinExist("ahk_class XLMAIN")
        Break
    Sleep(5000)
}
Sleep(3000)

; 9) Porta Excel in primo piano
WinActivate("ahk_class XLMAIN")
Sleep(3000)

; 10) Salva con nome (MAIUSC+F12)
Send("+{F12}")
Sleep(3000)

; 11) Clicca su "Altre opzioni..."
Click(795, 637)
Sleep(2000)

; 12) Clicca su "Sfoglia" per aprire finestra classica
Click(271, 471)
Sleep(2000)

; 13) Digita il percorso completo
DataOggi := FormatTime(, "yyyy-MM-dd")
NomeFile := "C:\Users\Utente\Documents\GIACENZE SITO\giacenze " . DataOggi . ".xlsx"
Sleep(500)
Send(NomeFile)
Sleep(500)
Send("{Enter}")
Sleep(2000)

; 14) Conferma eventuale sovrascrittura
Send("{Enter}")
Sleep(1500)

; 15) Chiudi Excel
Send("!{F4}")
Sleep(2000)
Send("n")
Sleep(1000)

; 16) Avvia upload FTP tramite Python
Run('pythonw "C:\Automazioni\TheFlow\upload_ftp.py"')
