import tkinter as tk
from tkinter import messagebox
import subprocess
import sys

APP_TITLE = "GAME SYSTEM"
BG = "#101827"
CARD = "#1b2940"
TEXT = "#f4f7fb"
MUTED = "#aab8cc"
ACCENT = "#69b7ff"


def show_status(mode):
    messagebox.showinfo(
        APP_TITLE,
        f"{mode} 선택\n\n현재 v0.1은 화면 시제품입니다.\n실제 운영체제 전환 기능은 아직 연결되지 않았습니다."
    )


def quit_app():
    root.destroy()


root = tk.Tk()
root.title(APP_TITLE)
root.configure(bg=BG)
root.attributes("-fullscreen", True)
root.bind("<Escape>", lambda event: root.attributes("-fullscreen", False))

container = tk.Frame(root, bg=BG)
container.pack(expand=True, fill="both", padx=30, pady=30)

tk.Label(
    container,
    text="GAME SYSTEM",
    font=("Arial", 34, "bold"),
    fg=TEXT,
    bg=BG
).pack(pady=(30, 8))

tk.Label(
    container,
    text="운영체제를 선택하세요",
    font=("Arial", 16),
    fg=MUTED,
    bg=BG
).pack(pady=(0, 28))


def make_button(label, command, color):
    button = tk.Button(
        container,
        text=label,
        command=command,
        font=("Arial", 20, "bold"),
        fg=TEXT,
        bg=color,
        activeforeground=TEXT,
        activebackground=ACCENT,
        relief="flat",
        bd=0,
        cursor="hand2",
        width=22,
        height=2
    )
    button.pack(pady=10)
    return button


make_button("WINDOWS", lambda: show_status("Windows"), CARD)
make_button("ANDROID", lambda: show_status("Android"), CARD)
make_button("종료", quit_app, "#39465a")

tk.Label(
    container,
    text="v0.1  |  Prototype only  |  ESC: 전체 화면 해제",
    font=("Arial", 10),
    fg=MUTED,
    bg=BG
).pack(side="bottom", pady=10)

root.mainloop()
