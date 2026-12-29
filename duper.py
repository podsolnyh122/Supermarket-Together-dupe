import threading
import time
import winsound
import keyboard
import pydirectinput

pydirectinput.PAUSE = 0
running = False


def click_and_f():
    pydirectinput.mouseDown(button="left")
    time.sleep(0.025)
    pydirectinput.mouseUp(button="left")

    time.sleep(0.015)  

    pydirectinput.keyDown("f")
    time.sleep(0.025)
    pydirectinput.keyUp("f")


def loop_worker():
    global running
    winsound.Beep(1000, 100)  

    while running:
        click_and_f()
        time.sleep(0.04) 


def toggle_macro():
    global running
    if not running:
        running = True
        threading.Thread(target=loop_worker, daemon=True).start()
    else:
        running = False
        winsound.Beep(400, 100)  


print("Home — start/stop. End — exit.")
keyboard.add_hotkey("home", toggle_macro)
keyboard.wait("end")
