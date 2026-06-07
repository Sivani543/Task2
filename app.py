import tkinter as tk
from datetime import datetime

LOG_FILE = "key_log.txt"

def log_key(event):
    key = event.keysym

    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} - {key}\n")

def view_logs():
    try:
        with open(LOG_FILE, "r") as f:
            content = f.read()
    except FileNotFoundError:
        content = "No logs yet."

    log_window = tk.Toplevel(root)
    log_window.title("Log Viewer")

    text = tk.Text(log_window, width=80, height=20)
    text.pack()
    text.insert("1.0", content)

def clear_logs():
    open(LOG_FILE, "w").close()

root = tk.Tk()
root.title("Keyboard Event Logger")

label = tk.Label(
    root,
    text="Type in the box below. Only keystrokes in this window are recorded."
)
label.pack(pady=10)

entry = tk.Text(root, height=10, width=50)
entry.pack()
entry.bind("<Key>", log_key)

view_btn = tk.Button(root, text="View Logs", command=view_logs)
view_btn.pack(pady=5)

clear_btn = tk.Button(root, text="Clear Logs", command=clear_logs)
clear_btn.pack(pady=5)

root.mainloop()