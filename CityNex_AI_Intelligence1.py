
import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("CITYNEX AI - Smart City Intelligence")
root.geometry("1200x750")
root.configure(bg="#07111F")

BG = "#07111F"
PANEL = "#101E30"
BLUE = "#168BFF"
WHITE = "#FFFFFF"
GRAY = "#91A4BB"
GREEN = "#00D69A"

# Sidebar
sidebar = tk.Frame(root, bg="#0B192B", width=230)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(sidebar, text="CITYNEX AI",
         font=("Arial", 23, "bold"),
         fg=BLUE, bg="#0B192B").pack(pady=(30, 5))

tk.Label(sidebar, text="SMART CITY INTELLIGENCE",
         font=("Arial", 8, "bold"),
         fg=GRAY, bg="#0B192B").pack(pady=(0, 30))

main = tk.Frame(root, bg=BG)
main.pack(side="left", fill="both", expand=True, padx=25, pady=25)

content = tk.Frame(main, bg=BG)
content.pack(fill="both", expand=True)

def clear_content():
    for widget in content.winfo_children():
        widget.destroy()

def heading(title, subtitle):
    tk.Label(content, text=title, font=("Arial", 26, "bold"),
             fg=WHITE, bg=BG).pack(anchor="w")

    tk.Label(content, text=subtitle, font=("Arial", 11),
             fg=GRAY, bg=BG).pack(anchor="w", pady=8)

def dashboard():
    clear_content()
    heading("Smart City Dashboard",
            "Welcome to CITYNEX AI Control Center")

    tk.Label(content, text="● SYSTEM STATUS: ONLINE",
             font=("Arial", 13, "bold"),
             fg=GREEN, bg=PANEL, padx=20, pady=18).pack(fill="x", pady=15)

    cards = tk.Frame(content, bg=BG)
    cards.pack(fill="x", pady=15)

    for title, value, color in [
        ("TRAFFIC LEVEL", "Normal", BLUE),
        ("AIR QUALITY", "Good", GREEN),
        ("ENERGY STATUS", "Active", "#F5B942")
    ]:
        card = tk.Frame(cards, bg=PANEL, padx=20, pady=25)
        card.pack(side="left", expand=True, fill="both", padx=7)

        tk.Label(card, text=title, fg=GRAY,
                 bg=PANEL, font=("Arial", 10, "bold")).pack()

        tk.Label(card, text=value, fg=color,
                 bg=PANEL, font=("Arial", 21, "bold")).pack(pady=12)

    tk.Label(content, text="WELCOME TO THE FUTURE",
             font=("Arial", 22, "bold"),
             fg=BLUE, bg=BG).pack(pady=45)

    tk.Label(content,
             text="Monitor | Analyze | Manage | Improve",
             font=("Arial", 14, "bold"),
             fg=GREEN, bg=BG).pack()

def traffic_control():
    clear_content()
    heading("AI Traffic Management",
            "Intelligent Traffic Monitoring and Analysis")

    panel = tk.Frame(content, bg=PANEL, padx=25, pady=25)
    panel.pack(fill="x", pady=20)

    tk.Label(panel, text="Traffic Monitoring System",
             font=("Arial", 18, "bold"),
             fg=BLUE, bg=PANEL).pack(anchor="w", pady=10)

    tk.Label(panel, text="Select Current Traffic Level:",
             font=("Arial", 12),
             fg=WHITE, bg=PANEL).pack(anchor="w", pady=10)

    traffic = tk.StringVar(value="Normal")

    dropdown = ttk.Combobox(
        panel,
        textvariable=traffic,
        values=["Low", "Normal", "High", "Very High"],
        state="readonly",
        font=("Arial", 12),
        width=25
    )
    dropdown.pack(anchor="w", pady=8)

    tk.Label(panel, text="Enter Estimated Vehicle Count:",
             font=("Arial", 12),
             fg=WHITE, bg=PANEL).pack(anchor="w", pady=10)

    vehicles = tk.Entry(panel, font=("Arial", 12), width=28)
    vehicles.pack(anchor="w", pady=8)

    result = tk.Frame(content, bg=PANEL, padx=20, pady=20)
    result.pack(fill="x", pady=10)

    def analyze():
        level = traffic.get()

        try:
            count = int(vehicles.get())
            if count < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid non-negative vehicle count."
            )
            return

        if level == "Low":
            status = "LOW TRAFFIC"
            advice = "Traffic is flowing smoothly."
            color = GREEN

        elif level == "Normal":
            status = "NORMAL TRAFFIC"
            advice = "Traffic conditions are stable."
            color = BLUE

        elif level == "High":
            status = "HIGH TRAFFIC"
            advice = "Consider alternate routes and traffic monitoring."
            color = "#F5B942"

        else:
            status = "VERY HIGH TRAFFIC"
            advice = "Congestion alert! Traffic management attention needed."
            color = "#FF6262"

        for widget in result.winfo_children():
            widget.destroy()

        tk.Label(result, text="TRAFFIC ANALYSIS RESULT",
                 font=("Arial", 16, "bold"),
                 fg=BLUE, bg=PANEL).pack(anchor="w", pady=8)

        tk.Label(result, text=status,
                 font=("Arial", 20, "bold"),
                 fg=color, bg=PANEL).pack(anchor="w", pady=8)

        tk.Label(result, text=f"Estimated Vehicles: {count}",
                 font=("Arial", 12),
                 fg=WHITE, bg=PANEL).pack(anchor="w", pady=5)

        tk.Label(result, text="AI Recommendation: " + advice,
                 font=("Arial", 11),
                 fg=GREEN, bg=PANEL,
                 wraplength=750, justify="left").pack(anchor="w", pady=8)

    tk.Button(panel, text="ANALYZE TRAFFIC",
              font=("Arial", 11, "bold"),
              bg=BLUE, fg=WHITE,
              activebackground="#086BC9",
              bd=0, padx=20, pady=12,
              command=analyze,
              cursor="hand2").pack(anchor="w", pady=18)

    tk.Label(result, text="Enter data and click Analyze Traffic.",
             fg=GRAY, bg=PANEL,
             font=("Arial", 11)).pack(anchor="w")

# Navigation
menu_items = [
    ("Dashboard", dashboard),
    ("Traffic Control", traffic_control),
]

def placeholder(name):
    clear_content()
    heading(name, "CITYNEX AI Management Module")
    tk.Label(content, text="Module coming soon...",
             font=("Arial", 18, "bold"),
             fg=BLUE, bg=BG).pack(pady=70)

menu_items += [
    ("Pollution Monitor", lambda: placeholder("Pollution Monitor")),
    ("Energy Management", lambda: placeholder("Energy Management")),
    ("Water Management", lambda: placeholder("Water Management")),
    ("Emergency Center", lambda: placeholder("Emergency Center")),
    ("AI City Assistant", lambda: placeholder("AI City Assistant")),
    ("Reports & Analytics", lambda: placeholder("Reports & Analytics"))
]

for name, function in menu_items:
    tk.Button(sidebar, text="  " + name,
              font=("Arial", 11),
              fg=WHITE, bg="#0B192B",
              activebackground="#183453",
              activeforeground=BLUE,
              bd=0, anchor="w",
              padx=15, pady=13,
              command=function,
              cursor="hand2").pack(fill="x", padx=8, pady=3)

tk.Label(main, text="CITYNEX AI | VERSION 2.0",
         font=("Arial", 9), fg=GRAY,
         bg=BG).pack(side="bottom", anchor="e")

dashboard()
root.mainloop()
