
import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("CITYNEX AI | Smart City Intelligence")
root.geometry("1200x750")
root.configure(bg="#07111F")
root.minsize(1000, 650)

# Colors
BG = "#07111F"
PANEL = "#101E30"
BLUE = "#168BFF"
WHITE = "#FFFFFF"
GRAY = "#91A4BB"
GREEN = "#00D69A"

# Sidebar
sidebar = tk.Frame(root, bg="#0B192B", width=240)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

logo = tk.Label(
    sidebar,
    text="CITYNEX AI",
    font=("Arial", 23, "bold"),
    fg=BLUE,
    bg="#0B192B"
)
logo.pack(pady=(30, 5))

tk.Label(
    sidebar,
    text="SMART CITY INTELLIGENCE",
    font=("Arial", 8, "bold"),
    fg=GRAY,
    bg="#0B192B"
).pack(pady=(0, 35))

# Navigation
def navigation(name):
    messagebox.showinfo("CITYNEX AI", name + " module selected!")

menu_items = [
    "Dashboard",
    "Traffic Control",
    "Pollution Monitor",
    "Energy Management",
    "Water Management",
    "Emergency Center",
    "AI City Assistant",
    "Reports & Analytics"
]

for item in menu_items:
    btn = tk.Button(
        sidebar,
        text="   " + item,
        font=("Arial", 11),
        fg=WHITE,
        bg="#0B192B",
        activebackground="#183453",
        activeforeground=BLUE,
        bd=0,
        anchor="w",
        padx=15,
        pady=13,
        cursor="hand2",
        command=lambda x=item: navigation(x)
    )
    btn.pack(fill="x", padx=10, pady=3)

# Main Content
main = tk.Frame(root, bg=BG)
main.pack(side="left", fill="both", expand=True, padx=25, pady=25)

# Header
tk.Label(
    main,
    text="Smart City Dashboard",
    font=("Arial", 27, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w")

tk.Label(
    main,
    text="Welcome to the CITYNEX AI Control Center",
    font=("Arial", 11),
    fg=GRAY,
    bg=BG
).pack(anchor="w", pady=(5, 25))

# Status
status = tk.Frame(main, bg=PANEL, padx=20, pady=15)
status.pack(fill="x", pady=10)

tk.Label(
    status,
    text="● SYSTEM STATUS: ONLINE",
    font=("Arial", 12, "bold"),
    fg=GREEN,
    bg=PANEL
).pack(anchor="w")

# Dashboard Cards
cards = tk.Frame(main, bg=BG)
cards.pack(fill="x", pady=20)

def create_card(title, value, color):
    card = tk.Frame(cards, bg=PANEL, padx=20, pady=22)
    card.pack(side="left", expand=True, fill="both", padx=7)

    tk.Label(
        card, text=title,
        font=("Arial", 10, "bold"),
        fg=GRAY, bg=PANEL
    ).pack(anchor="w")

    tk.Label(
        card, text=value,
        font=("Arial", 23, "bold"),
        fg=color, bg=PANEL
    ).pack(anchor="w", pady=12)

create_card("TRAFFIC LEVEL", "Normal", BLUE)
create_card("AIR QUALITY", "Good", GREEN)
create_card("ENERGY STATUS", "Active", "#F5B942")

# Welcome Panel
welcome = tk.Frame(main, bg=PANEL, padx=25, pady=25)
welcome.pack(fill="both", expand=True, pady=15)

tk.Label(
    welcome,
    text="WELCOME TO THE FUTURE",
    font=("Arial", 19, "bold"),
    fg=BLUE,
    bg=PANEL
).pack(anchor="w", pady=10)

tk.Label(
    welcome,
    text="An intelligent platform for smarter city management.",
    font=("Arial", 12),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", pady=8)

tk.Label(
    welcome,
    text="Monitor | Analyze | Manage | Improve",
    font=("Arial", 11, "bold"),
    fg=GREEN,
    bg=PANEL
).pack(anchor="w", pady=15)

tk.Label(
    main,
    text="CITYNEX AI  |  PROJECT VERSION 1.0",
    font=("Arial", 9),
    fg=GRAY,
    bg=BG
).pack(anchor="e", pady=8)

root.mainloop()
