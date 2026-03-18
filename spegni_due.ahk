; chiudi_due.ahk - AutoHotkey v2
; Spegne il software Due

CoordMode("Mouse", "Screen")

; Aspetta 3 secondi per sicurezza
Sleep(3000)

; 1) Click su DUE
Click(28, 42)
Sleep(1500)

; 2) Click su voce Esci da Due
Click(50, 92)
Sleep(1000)

; 3) Click su Sì
Send("{Enter}")
;Click(970, 589)

