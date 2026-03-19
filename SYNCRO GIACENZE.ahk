; Premi ESC per interrompere lo script
Esc::ExitApp

; keepalive.ahk - AutoHotkey v2
CoordMode("Mouse", "Screen")
Run('pythonw "C:\Automazioni\TheFlow\avviso.py"')
Loop 120  ; 120 volte x 1 minuto = 2 ore
{
    MouseMove(1, 0, 0, "R")
    Sleep(100)
    MouseMove(-1, 0, 0, "R")
    Sleep(59900)  ; aspetta 1 minuto
}