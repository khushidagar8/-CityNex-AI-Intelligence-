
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
    heading("Smart City Dashboard", "Welcome to CITYNEX AI Control Center")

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

    tk.Label(content, text="Monitor | Analyze | Manage | Improve",
             font=("Arial", 14, "bold"),
             fg=GREEN, bg=BG).pack()

def traffic_control():
    clear_content()
    heading("AI Traffic Management", "Intelligent Traffic Monitoring")

    panel = tk.Frame(content, bg=PANEL, padx=25, pady=25)
    panel.pack(fill="x", pady=20)

    traffic = tk.StringVar(value="Normal")

    tk.Label(panel, text="Select Traffic Level:",
             fg=WHITE, bg=PANEL).pack(anchor="w")

    ttk.Combobox(panel, textvariable=traffic,
                 values=["Low", "Normal", "High", "Very High"],
                 state="readonly", width=25).pack(anchor="w", pady=10)

    tk.Label(panel, text="Vehicle Count:",
             fg=WHITE, bg=PANEL).pack(anchor="w")

    vehicles = tk.Entry(panel)
    vehicles.pack(anchor="w", pady=10)

    result = tk.Label(panel, text="", fg=GREEN,
                      bg=PANEL, font=("Arial", 12))
    result.pack(anchor="w", pady=10)

    def analyze():
        try:
            count = int(vehicles.get())
            if count < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter valid vehicle count")
            return

        advice = {
            "Low": "Traffic is smooth.",
            "Normal": "Traffic is stable.",
            "High": "Consider alternate routes.",
            "Very High": "Congestion alert!"
        }

        result.config(text=f"TRAFFIC: {traffic.get()}\n"
                           f"Vehicles: {count}\n"
                           f"AI Advice: {advice[traffic.get()]}")

    tk.Button(panel, text="ANALYZE TRAFFIC",
              bg=BLUE, fg=WHITE, command=analyze,
              padx=20, pady=10).pack(anchor="w", pady=10)

def pollution_monitor():
    clear_content()
    heading("AI Pollution Monitoring", "Environmental Intelligence")

    panel = tk.Frame(content, bg=PANEL, padx=25, pady=20)
    panel.pack(fill="x", pady=15)

    entries = {}

    for name in ["AQI", "PM2.5", "PM10", "CO2"]:
        tk.Label(panel, text=name + " Value:",
                 fg=WHITE, bg=PANEL).pack(anchor="w", pady=5)
        entry = tk.Entry(panel)
        entry.pack(anchor="w")
        entries[name] = entry

    result = tk.Label(panel, text="", fg=GREEN,
                      bg=PANEL, font=("Arial", 12))
    result.pack(anchor="w", pady=15)

    def analyze():
        try:
            values = {k: float(v.get()) for k, v in entries.items()}
            if any(v < 0 for v in values.values()):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter valid non-negative values")
            return

        aqi = values["AQI"]

        if aqi <= 50:
            status, advice = "GOOD", "Air quality is satisfactory."
        elif aqi <= 100:
            status, advice = "MODERATE", "Sensitive people should monitor air."
        elif aqi <= 200:
            status, advice = "POOR", "Reduce prolonged outdoor exposure."
        elif aqi <= 300:
            status, advice = "VERY POOR", "Limit outdoor activities."
        else:
            status, advice = "SEVERE", "Follow official health advisories."

        result.config(
            text=f"AQI: {aqi} | {status}\n"
                 f"PM2.5: {values['PM2.5']} | PM10: {values['PM10']}\n"
                 f"CO2: {values['CO2']}\nRecommendation: {advice}"
        )

    tk.Button(panel, text="ANALYZE AIR QUALITY",
              bg=BLUE, fg=WHITE, command=analyze,
              padx=20, pady=10).pack(anchor="w", pady=10)

def energy_management():
    clear_content()
    heading("Smart Energy Management",
            "Monitor Electricity and Solar Energy Usage")

    panel = tk.Frame(content, bg=PANEL, padx=25, pady=20)
    panel.pack(fill="x", pady=15)

    entries = []

    for label in ["Electricity Consumption (kWh)",
                  "Solar Energy Generated (kWh)",
                  "Electricity Rate (Rs per Unit)"]:
        tk.Label(panel, text=label, fg=WHITE,
                 bg=PANEL).pack(anchor="w", pady=5)
        entry = tk.Entry(panel, width=25)
        entry.pack(anchor="w", pady=4)
        entries.append(entry)

    result = tk.Frame(content, bg=PANEL, padx=20, pady=20)
    result.pack(fill="x", pady=10)

    def calculate():
        try:
            consumption, solar, rate = [
                float(e.get()) for e in entries
            ]
            if min(consumption, solar, rate) < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter valid values")
            return

        net = max(0, consumption - solar)
        cost = net * rate

        for widget in result.winfo_children():
            widget.destroy()

        tk.Label(result, text="ENERGY REPORT",
                 font=("Arial", 16, "bold"),
                 fg=BLUE, bg=PANEL).pack(anchor="w")

        for line in [
            f"Consumption: {consumption} kWh",
            f"Solar Generation: {solar} kWh",
            f"Net Grid Usage: {net} kWh",
            f"Estimated Cost: Rs. {cost:.2f}"
        ]:
            tk.Label(result, text=line, fg=WHITE,
                     bg=PANEL, font=("Arial", 12)).pack(anchor="w", pady=4)

    tk.Button(panel, text="ANALYZE ENERGY",
              bg=BLUE, fg=WHITE, command=calculate,
              padx=20, pady=10).pack(anchor="w", pady=10)

def water_management():
    clear_content()
    heading("Smart Water Management",
            "Water Monitoring and Conservation System")

    panel = tk.Frame(content, bg=PANEL, padx=25, pady=20)
    panel.pack(fill="x", pady=15)

    tk.Label(panel, text="WATER INTELLIGENCE SYSTEM",
             font=("Arial", 18, "bold"),
             fg=BLUE, bg=PANEL).pack(anchor="w", pady=10)

    labels = [
        "Water Tank Capacity (Litres)",
        "Current Water Level (Litres)",
        "Daily Water Consumption (Litres)",
        "Water Quality Reading (pH)"
    ]

    entries = []

    for label in labels:
        tk.Label(panel, text=label,
                 fg=WHITE, bg=PANEL,
                 font=("Arial", 11)).pack(anchor="w", pady=5)

        entry = tk.Entry(panel, font=("Arial", 12), width=25)
        entry.pack(anchor="w", pady=3)
        entries.append(entry)

    result = tk.Frame(content, bg=PANEL, padx=20, pady=20)
    result.pack(fill="x", pady=10)

    def analyze_water():
        try:
            capacity, level, usage, ph = [
                float(e.get()) for e in entries
            ]

            if capacity <= 0 or level < 0 or usage < 0:
                raise ValueError

            if level > capacity or ph > 14:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter valid values. Tank level must not exceed capacity."
            )
            return

        percentage = (level / capacity) * 100

        if percentage < 25:
            tank_status = "LOW WATER LEVEL"
            color = "#FF6262"
            advice = "Water reserve is low. Check supply."
        elif percentage < 75:
            tank_status = "NORMAL WATER LEVEL"
            color = "#F5B942"
            advice = "Monitor daily water consumption."
        else:
            tank_status = "HIGH WATER LEVEL"
            color = GREEN
            advice = "Water reserve is sufficient."

        if 6.5 <= ph <= 8.5:
            quality = "pH within common reference range"
        else:
            quality = "pH outside common reference range"

        if usage > 0:
            remaining_days = level / usage
        else:
            remaining_days = None

        for widget in result.winfo_children():
            widget.destroy()

        tk.Label(result, text="WATER ANALYSIS REPORT",
                 font=("Arial", 16, "bold"),
                 fg=BLUE, bg=PANEL).pack(anchor="w", pady=5)

        tk.Label(result, text=tank_status,
                 font=("Arial", 19, "bold"),
                 fg=color, bg=PANEL).pack(anchor="w", pady=5)

        tk.Label(result,
                 text=f"Tank Level: {percentage:.1f}%",
                 fg=WHITE, bg=PANEL).pack(anchor="w", pady=4)

        tk.Label(result,
                 text=f"Water Quality: {quality}",
                 fg=WHITE, bg=PANEL).pack(anchor="w", pady=4)

        if remaining_days is not None:
            tk.Label(result,
                     text=f"Estimated Reserve: {remaining_days:.1f} days",
                     fg=WHITE, bg=PANEL).pack(anchor="w", pady=4)

        tk.Label(result, text="Recommendation: " + advice,
                 font=("Arial", 11, "bold"),
                 fg=GREEN, bg=PANEL).pack(anchor="w", pady=8)

        tk.Label(result,
                 text="Note: pH alone cannot establish drinking-water safety.",
                 fg=GRAY, bg=PANEL).pack(anchor="w")

    tk.Button(panel, text="ANALYZE WATER",
              bg=BLUE, fg=WHITE, bd=0,
              padx=20, pady=12,
              command=analyze_water).pack(anchor="w", pady=15)

def placeholder(name):
    clear_content()
    heading(name, "CITYNEX AI Management Module")
    tk.Label(content, text="Module coming soon...",
             font=("Arial", 18, "bold"),
             fg=BLUE, bg=BG).pack(pady=70)

menu_items = [
    ("Dashboard", dashboard),
    ("Traffic Control", traffic_control),
    ("Pollution Monitor", pollution_monitor),
    ("Energy Management", energy_management),
    ("Water Management", water_management),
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
              command=function).pack(fill="x", padx=8, pady=3)

tk.Label(main, text="CITYNEX AI | VERSION 5.0",
         font=("Arial", 9), fg=GRAY,
         bg=BG).pack(side="bottom", anchor="e")

dashboard()
root.mainloop()
