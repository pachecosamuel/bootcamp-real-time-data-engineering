
import pyautogui
import time

INTERVALO = 10  # segundos

print("Auto-clicker iniciado!")
print("Pressione CTRL + C no terminal para interromper.")

try:
    while True:
        pyautogui.click(clicks=4, interval=0.1)
        print("Dois cliques executados.")
        time.sleep(INTERVALO)

except KeyboardInterrupt:
    print("\nAuto-clicker encerrado.")
