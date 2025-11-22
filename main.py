import tkinter as tk
from vm_monitor import VMSystemMonitor

if __name__ == "__main__":
    root = tk.Tk()
    app = VMSystemMonitor(root)
    root.mainloop()
