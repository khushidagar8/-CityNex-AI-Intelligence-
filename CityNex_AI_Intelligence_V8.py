def reports_analytics():
    clear_content()
    heading(
        "Reports & Analytics",
        "City performance and emergency report analysis"
    )

    reports = emergency_reports if "emergency_reports" in globals() else []

    total = len(reports)
    pending = 0
    resolved = 0

    for report in reports:
        status = str(report.get("status", "")).lower()

        if status == "resolved":
            resolved += 1
        else:
            pending += 1

    cards = tk.Frame(content, bg=BG)
    cards.pack(fill="x", pady=15)

    metrics = [
        ("Total Reports", total, BLUE),
        ("Pending Reports", pending, "#F39C12"),
        ("Resolved Reports", resolved, GREEN)
    ]

    for title, value, color in metrics:
        card = tk.Frame(cards, bg=PANEL, padx=20, pady=20)
        card.pack(side="left", expand=True, fill="x", padx=7)

        tk.Label(
            card,
            text=title,
            bg=PANEL,
            fg=GRAY,
            font=("Arial", 11)
        ).pack()

        tk.Label(
            card,
            text=str(value),
            bg=PANEL,
            fg=color,
            font=("Arial", 25, "bold")
        ).pack(pady=8)

    chart_frame = tk.Frame(content, bg=PANEL, padx=20, pady=15)
    chart_frame.pack(fill="both", expand=True, pady=15)

    tk.Label(
        chart_frame,
        text="Emergency Report Overview",
        bg=PANEL,
        fg=WHITE,
        font=("Arial", 16, "bold")
    ).pack(anchor="w")

    chart = tk.Canvas(
        chart_frame,
        bg=PANEL,
        height=260,
        highlightthickness=0
    )
    chart.pack(fill="both", expand=True, pady=10)

    chart.create_line(50, 210, 650, 210, fill=GRAY, width=2)

    values = [
        ("Total", total, BLUE),
        ("Pending", pending, "#F39C12"),
        ("Resolved", resolved, GREEN)
    ]

    max_value = max([item[1] for item in values] + [1])

    for i, (label, value, color) in enumerate(values):
        x = 130 + i * 190
        bar_height = (value / max_value) * 150

        chart.create_rectangle(
            x, 210 - bar_height,
            x + 65, 210,
            fill=color,
            outline=""
        )

        chart.create_text(
            x + 32, 210 - bar_height - 15,
            text=str(value),
            fill=WHITE,
            font=("Arial", 11, "bold")
        )

        chart.create_text(
            x + 32, 230,
            text=label,
            fill=GRAY,
            font=("Arial", 10)
        )

    tk.Label(
        content,
        text="Note: Analytics are based on reports recorded during this session.",
        bg=BG,
        fg=GRAY,
        font=("Arial", 9)
    ).pack(anchor="w", pady=5)
