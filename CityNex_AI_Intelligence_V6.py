
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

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

emergency_reports = []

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
    tk.Label(content, text=title, font=("Arial", 25, "bold"),
             fg=WHITE, bg=BG).pack(anchor="w")
    tk.Label(content, text=subtitle, font=("Arial", 10),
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
        ("ENERGY STATUS", "Active", "#F5B942"),
        ("EMERGENCY REPORTS", str(len(emergency_reports)), "#FF6262")
    ]:
        card = tk.Frame(cards, bg=PANEL, padx=12, pady=22)
        card.pack(side="left", expand=True, fill="both", padx=5)

        tk.Label(card, text=title, fg=GRAY,
                 bg=PANEL, font=("Arial", 9, "bold")).pack()
        tk.Label(card, text=value, fg=color,
                 bg=PANEL, font=("Arial", 19, "bold")).pack(pady=12)

    tk.Label(content, text="WELCOME TO THE FUTURE",
             font=("Arial", 22, "bold"),
             fg=BLUE, bg=BG).pack(pady=40)

    tk.Label(content, text="Monitor | Analyze | Manage | Improve",
             font=("Arial", 14, "bold"),
             fg=GREEN, bg=BG).pack()

def traffic_control():
    clear_content()
    heading("AI Traffic Management", "Intelligent Traffic Monitoring")

    panel = tk.Frame(content, bg=PANEL, padx=25, pady=20)
    panel.pack(fill="x", pady=15)

    traffic = tk.StringVar(value="Normal")

    tk.Label(panel, text="Traffic Level:",
             fg=WHITE, bg=PANEL).pack(anchor="w")

    ttk.Combobox(panel, textvariable=traffic,
                 values=["Low", "Normal", "High", "Very High"],
                 state="readonly").pack(anchor="w", pady=8)

    tk.Label(panel, text="Vehicle Count:",
             fg=WHITE, bg=PANEL).pack(anchor="w")

    vehicles = tk.Entry(panel)
    vehicles.pack(anchor="w", pady=8)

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

        result.config(text=f"Traffic: {traffic.get()}\n"
                           f"Vehicles: {count}\n"
                           f"Recommendation: {advice[traffic.get()]}")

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
                 fg=WHITE, bg=PANEL).pack(anchor="w", pady=4)
        entry = tk.Entry(panel)
        entry.pack(anchor="w")
        entries[name] = entry

    result = tk.Label(panel, text="", fg=GREEN,
                      bg=PANEL, font=("Arial", 12))
    result.pack(anchor="w", pady=10)

    def analyze():
        try:
            values = {k: float(v.get()) for k, v in entries.items()}
            if any(v < 0 for v in values.values()):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter valid values")
            return

        aqi = values["AQI"]

        if aqi <= 50:
            status = "GOOD"
        elif aqi <= 100:
            status = "MODERATE"
        elif aqi <= 200:
            status = "POOR"
        elif aqi <= 300:
            status = "VERY POOR"
        else:
            status = "SEVERE"

        result.config(text=f"AQI: {aqi} | {status}\n"
                           f"PM2.5: {values['PM2.5']}\n"
                           f"PM10: {values['PM10']}\n"
                           f"CO2: {values['CO2']}")

    tk.Button(panel, text="ANALYZE AIR QUALITY",
              bg=BLUE, fg=WHITE, command=analyze,
              padx=20, pady=10).pack(anchor="w", pady=10)

def energy_management():
    clear_content()
    heading("Smart Energy Management", "Electricity and Solar Analysis")

    panel = tk.Frame(content, bg=PANEL, padx=25, pady=20)
    panel.pack(fill="x", pady=15)

    entries = []

    for label in ["Electricity Consumption (kWh)",
                  "Solar Generation (kWh)",
                  "Electricity Rate (Rs)"]:
        tk.Label(panel, text=label, fg=WHITE,
                 bg=PANEL).pack(anchor="w", pady=5)
        entry = tk.Entry(panel)
        entry.pack(anchor="w")
        entries.append(entry)

    result = tk.Label(panel, text="", fg=GREEN,
                      bg=PANEL, font=("Arial", 12))
    result.pack(anchor="w", pady=10)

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
        result.config(text=f"Net Usage: {net} kWh\n"
                           f"Estimated Cost: Rs. {net * rate:.2f}")

    tk.Button(panel, text="ANALYZE ENERGY",
              bg=BLUE, fg=WHITE, command=calculate,
              padx=20, pady=10).pack(anchor="w", pady=10)

def water_management():
    clear_content()
    heading("Smart Water Management", "Water Monitoring System")

    panel = tk.Frame(content, bg=PANEL, padx=25, pady=20)
    panel.pack(fill="x", pady=15)

    labels = ["Tank Capacity (Litres)", "Current Water Level (Litres)",
              "Daily Consumption (Litres)", "Water pH"]

    entries = []

    for label in labels:
        tk.Label(panel, text=label, fg=WHITE,
                 bg=PANEL).pack(anchor="w", pady=4)
        entry = tk.Entry(panel)
        entry.pack(anchor="w")
        entries.append(entry)

    result = tk.Label(panel, text="", fg=GREEN,
                      bg=PANEL, font=("Arial", 12))
    result.pack(anchor="w", pady=10)

    def analyze():
        try:
            capacity, level, usage, ph = [
                float(e.get()) for e in entries
            ]
            if capacity <= 0 or level < 0 or usage < 0:
                raise ValueError
            if level > capacity or not 0 <= ph <= 14:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter valid water values")
            return

        percent = level / capacity * 100
        status = "LOW" if percent < 25 else "NORMAL" if percent < 75 else "HIGH"

        days = level / usage if usage else None

        result.config(
            text=f"Tank Level: {percent:.1f}%\n"
                 f"Status: {status}\n"
                 f"Estimated Reserve: {days:.1f} days"
                 if days is not None else
                 f"Tank Level: {percent:.1f}%\nStatus: {status}\n"
                 "Estimated Reserve: Not available"
        )

    tk.Button(panel, text="ANALYZE WATER",
              bg=BLUE, fg=WHITE, command=analyze,
              padx=20, pady=10).pack(anchor="w", pady=10)

def emergency_center():
    clear_content()
    heading("Emergency Management Center",
            "Register and Track City Emergency Reports")

    panel = tk.Frame(content, bg=PANEL, padx=20, pady=15)
    panel.pack(fill="x", pady=10)

    tk.Label(panel, text="NEW EMERGENCY REPORT",
             font=("Arial", 16, "bold"),
             fg=BLUE, bg=PANEL).pack(anchor="w", pady=8)

    tk.Label(panel, text="Emergency Type:",
             fg=WHITE, bg=PANEL).pack(anchor="w")

    emergency_type = tk.StringVar(value="Medical Assistance")

    ttk.Combobox(panel, textvariable=emergency_type,
                 values=["Medical Assistance", "Fire Incident",
                         "Flood Alert", "Road Accident",
                         "Water Supply Issue", "Other"],
                 state="readonly", width=30).pack(anchor="w", pady=6)

    tk.Label(panel, text="Location:",
             fg=WHITE, bg=PANEL).pack(anchor="w")

    location = tk.Entry(panel, width=35)
    location.pack(anchor="w", pady=6)

    tk.Label(panel, text="Priority:",
             fg=WHITE, bg=PANEL).pack(anchor="w")

    priority = tk.StringVar(value="Medium")

    ttk.Combobox(panel, textvariable=priority,
                 values=["Low", "Medium", "High"],
                 state="readonly", width=30).pack(anchor="w", pady=6)

    tk.Label(panel, text="Description:",
             fg=WHITE, bg=PANEL).pack(anchor="w")

    description = tk.Text(panel, width=55, height=3,
                          bg="#172B42", fg=WHITE,
                          insertbackground=WHITE)
    description.pack(anchor="w", pady=6)

    def register():
        place = location.get().strip()
        details = description.get("1.0", "end").strip()

        if not place or not details:
            messagebox.showwarning(
                "Missing Information",
                "Please enter location and description."
            )
            return

        report = {
            "id": len(emergency_reports) + 1,
            "type": emergency_type.get(),
            "location": place,
            "priority": priority.get(),
            "description": details,
            "status": "Open",
            "time": datetime.now().strftime("%d-%m-%Y %H:%M")
        }

        emergency_reports.append(report)

        messagebox.showinfo(
            "Report Registered",
            f"Report #{report['id']} registered successfully."
        )

        emergency_center()

    tk.Button(panel, text="REGISTER REPORT",
              bg="#D94A55", fg=WHITE,
              padx=20, pady=10,
              command=register).pack(anchor="w", pady=10)

    tk.Button(content, text="VIEW ALL EMERGENCY REPORTS",
              bg=BLUE, fg=WHITE, padx=15, pady=10,
              command=view_reports).pack(anchor="w", pady=8)

def view_reports():
    clear_content()
    heading("Emergency Reports", "All Registered City Reports")

    if not emergency_reports:
        tk.Label(content, text="No reports registered yet.",
                 fg=GRAY, bg=BG,
                 font=("Arial", 14)).pack(pady=30)
        return

    columns = ("ID", "TYPE", "LOCATION", "PRIORITY", "STATUS")

    table = ttk.Treeview(content, columns=columns, show="headings")

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=120)

    table.pack(fill="both", expand=True, pady=15)

    for report in emergency_reports:
        table.insert("", "end", values=(
            report["id"], report["type"],
            report["location"], report["priority"],
            report["status"]
        ))

    def update_status():
        selected = table.selection()

        if not selected:
            messagebox.showwarning("Select Report",
                                   "Please select a report.")
            return

        report_id = table.item(selected[0])["values"][0]

        for report in emergency_reports:
            if report["id"] == report_id:
                report["status"] = "Resolved"

        messagebox.showinfo("Updated", "Report marked as resolved.")
        view_reports()

    tk.Button(content, text="MARK SELECTED AS RESOLVED",
              bg=GREEN, fg="#07111F",
              padx=15, pady=10,
              command=update_status).pack(anchor="w")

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
    ("Emergency Center", emergency_center),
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

tk.Label(main, text="CITYNEX AI | VERSION 6.0",
         font=("Arial", 9), fg=GRAY,
         bg=BG).pack(side="bottom", anchor="e")

dashboard()
root.mainloop()
