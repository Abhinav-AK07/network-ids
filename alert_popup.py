import tkinter as tk

def show_alert():

    root = tk.Tk()
    root.title("Security Alert")

    root.geometry("420x220")
    root.configure(bg="white")

    title = tk.Label(
        root,
        text="⚠ Intrusion Detected",
        font=("Arial",18,"bold"),
        fg="red",
        bg="white"
    )
    title.pack(pady=15)

    message = tk.Label(
        root,
        text="Suspicious network activity detected.\nYour system may be under attack.",
        font=("Arial",12),
        bg="white"
    )
    message.pack(pady=10)

    btn = tk.Button(
        root,
        text="Ignore",
        command=root.destroy,
        width=12,
        bg="orange"
    )
    btn.pack(pady=15)

    root.mainloop()