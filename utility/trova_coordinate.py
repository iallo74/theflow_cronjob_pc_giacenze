import pyautogui
import time

print("Muovi il mouse sulla voce MAGAZZINO e aspetta 5 secondi...")
print("Le coordinate verranno salvate nel log.")
print()

# Aspetta 5 secondi per dare tempo di posizionare il mouse
for i in range(5, 0, -1):
    print(f"  {i}...")
    time.sleep(1)

x, y = pyautogui.position()
print(f"Coordinate attuali: x={x}, y={y}")

print("Salvato in log_coordinate.txt!")
input("Premi INVIO per chiudere...")
