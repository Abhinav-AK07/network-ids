import tkinter as tk
import threading
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from packet_sniffer import start_sniffing

packet_count = 0
attack_count = 0

packet_data = []
attack_data = []


def update_dashboard(packet_inc=0, attack_inc=0):

    global packet_count, attack_count

    packet_count += packet_inc
    attack_count += attack_inc

    packet_label.config(text=f"Packets Analyzed: {packet_count}")
    attack_label.config(text=f"Attacks Detected: {attack_count}")

    packet_data.append(packet_count)
    attack_data.append(attack_count)

    ax.clear()
    ax.plot(packet_data, label="Packets")
    ax.plot(attack_data, label="Attacks", color="red")
    ax.legend()

    canvas.draw()


def start_monitoring():

    threading.Thread(
        target=start_sniffing,
        args=(update_dashboard,),
        daemon=True
    ).start()


root = tk.Tk()
root.title("Network Intrusion Detection Dashboard")
root.geometry("700x500")

title = tk.Label(
    root,
    text="Network Intrusion Detection System",
    font=("Arial",18,"bold")
)
title.pack(pady=10)

packet_label = tk.Label(root,text="Packets Analyzed: 0",font=("Arial",14))
packet_label.pack()

attack_label = tk.Label(root,text="Attacks Detected: 0",font=("Arial",14))
attack_label.pack()

fig, ax = plt.subplots(figsize=(6,3))

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()

start_btn = tk.Button(
    root,
    text="Start Monitoring",
    font=("Arial",12),
    command=start_monitoring
)

start_btn.pack(pady=10)

root.mainloop()