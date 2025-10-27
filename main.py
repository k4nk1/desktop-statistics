from pynput import keyboard, mouse
import threading
import math
import pystray
from PIL import Image
import signal

counts = {}
distances = {'cursor': 0, 'scroll': 0}
last_pos = []
start_up = True

#
#Event Listener
#
def keyboard_listener():
    def on_release(key):
        counts[key] = counts.get(key, 0) + 1
    
    with keyboard.Listener(on_release=on_release) as listener:
        listener.join()

def mouse_listener():
    def on_move(x, y):
        current_pos = [x, y]
        if len(last_pos) == 2:
            distances['cursor'] += math.dist(last_pos, current_pos)
        last_pos[:] = current_pos

    def on_click(x, y, button, pressed):
        if not pressed: return
        counts[button] = counts.get(button, 0) + 1
    
    def on_scroll(x, y, dx, dy):
        distances['scroll'] += math.dist([0, 0], [dx, dy])
    
    with mouse.Listener(on_move=on_move, on_click=on_click, on_scroll=on_scroll) as listener:
        listener.join()


#
#Tray
#
def open_window():
    pass

def register_startup():
    pass

def exit_app():
    pass

#
#Save data
#
def on_exit():
    pass

if __name__ == '__main__':
    #signal handler
    signal.signal(signal.SIGTERM, on_exit)

    #Threads
    keyboard_thread = threading.Thread(target=keyboard_listener, daemon=True)
    mouse_thread = threading.Thread(target=mouse_listener, daemon=True)
    keyboard_thread.start()
    mouse_thread.start()

    #Tray
    image = Image.open('icon.png')
    menu = pystray.Menu(pystray.MenuItem('Open', open_window, default=True), pystray.MenuItem('Start-up', register_startup, checked=start_up), pystray.MenuItem('Exit', on_exit))
    icon = pystray.Icon('desktop_statistics', image, 'Desktop Statistics', menu)
    icon.run()