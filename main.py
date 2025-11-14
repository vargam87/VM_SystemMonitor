import tkinter as tk
from tkinter import messagebox
import datetime
import vm_sysutils
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class VMSystemMonitor:
    def __init__(self, root):
        self.root = root
        self.root.title("VM_IKUNZH System Monitor")

        self.cpu_label = tk.Label(root, text="CPU: - %", font=("Arial", 14))
        self.cpu_label.pack(pady=5)

        self.memory_label = tk.Label(root, text="Memória: - %", font=("Arial", 14))
        self.memory_label.pack(pady=5)

        self.disk_label = tk.Label(root, text="Lemez: - %", font=("Arial", 14))
        self.disk_label.pack(pady=5)

        self.update_button = tk.Button(root, text="Frissítés", command=self.update_stats)
        self.update_button.pack(pady=5)

        self.save_button = tk.Button(root, text="Mentés logba", command=self.vm_save_log)
        self.save_button.pack(pady=5)

        self.cpu_data = []
        self.memory_data = []
        self.time_data = []

        self.fig, self.ax = plt.subplots(2, 1, figsize=(5, 4))
        self.fig.tight_layout(pad=3.0)

        self.cpu_line, = self.ax[0].plot([], [], label="CPU %")
        self.ax[0].set_title("CPU kihasználtság")
        self.ax[0].set_ylim(0, 100)
        self.ax[0].set_xlim(0, 10)
        self.ax[0].set_ylabel("%")
        self.ax[0].set_xlabel("Eltelt idő (s)")
        self.ax[0].legend(loc="upper right")

        self.memory_line, = self.ax[1].plot([], [], label="Memória %")
        self.ax[1].set_title("Memória használat")
        self.ax[1].set_ylim(0, 100)
        self.ax[1].set_xlim(0, 10)
        self.ax[1].set_ylabel("%")
        self.ax[1].set_xlabel("Eltelt idő (s)")
        self.ax[1].legend(loc="upper right")

        self.canvas = FigureCanvasTkAgg(self.fig, master=root)
        self.canvas.get_tk_widget().pack(pady=10)

        self.last_cpu = 0
        self.last_mem = 0
        self.last_disk = 0

        self.auto_update()

    def vm_save_log(self):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = (
            f"{now} | CPU: {self.last_cpu}% | "
            f"Memória: {self.last_mem}% | Lemez: {self.last_disk}%\n"
        )

        with open("system_log.txt", "a", encoding="utf-8") as f:
            f.write(line)

        messagebox.showinfo("Log", "Adatok elmentve a system_log.txt fájlba.")

    def update_stats(self):
        cpu = vm_sysutils.vm_get_cpu_usage()
        mem = vm_sysutils.vm_get_memory_usage()
        disk = vm_sysutils.vm_get_disk_usage()

        self.last_cpu = cpu
        self.last_mem = mem
        self.last_disk = disk

        self.cpu_label.config(text=f"CPU: {cpu} %")
        self.memory_label.config(text=f"Memória: {mem} %")
        self.disk_label.config(text=f"Lemez: {disk} %")

        if len(self.time_data) == 0:
            t = 0
        else:
            t = self.time_data[-1] + 5

        self.time_data.append(t)
        self.cpu_data.append(cpu)
        self.memory_data.append(mem)

        self.time_data = self.time_data[-10:]
        self.cpu_data = self.cpu_data[-10:]
        self.memory_data = self.memory_data[-10:]

        self.cpu_line.set_data(self.time_data, self.cpu_data)
        self.memory_line.set_data(self.time_data, self.memory_data)

        if self.time_data:
            self.ax[0].set_xlim(self.time_data[0], self.time_data[-1])
            self.ax[1].set_xlim(self.time_data[0], self.time_data[-1])

        self.canvas.draw()

    def auto_update(self):
        self.update_stats()
        self.root.after(5000, self.auto_update)


if __name__ == "__main__":
    root = tk.Tk()
    app = VMSystemMonitor(root)
    root.mainloop()

