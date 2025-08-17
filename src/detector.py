import psutil
import tkinter as tk
from tkinter import messagebox

SUSPICIOUS_SCRIPT_NAMES = ["keylogger.py", "malicious_script.py", "hack.py"]

def show_alert(pid, script_name):
    root = tk.Tk()
    root.withdraw()
    messagebox.showwarning(
        "Alert: Suspicious Process Detected",
        f"A potentially malicious script has been detected running. \n\n"
        f"Process ID (PID): {pid}\n"
        f"Script Name: {script_name}\n\n"
        "Please investigate this process."
    )
    root.destroy()

def scan_processes():
    print("Scanning Running Processes...")

    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            if "python" in proc.info['name'].lower():
                if proc.info['cmdline'] and len(proc.info['cmdline']) > 1:
                    script_name = proc.info['cmdline'][1]

                    if any(s in script_name for s in SUSPICIOUS_SCRIPT_NAMES):
                        print(f"   [!] ALERT: Found suspicious process!")
                        show_alert(proc.info['pid'], script_name)
                        break
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass

if __name__ == "__main__":
    scan_processes()