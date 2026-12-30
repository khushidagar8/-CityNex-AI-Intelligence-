
def ai_city_assistant():
    clear_content()
    heading("AI City Assistant",
            "Your Smart City Virtual Assistant")

    panel = tk.Frame(content, bg=PANEL, padx=20, pady=15)
    panel.pack(fill="both", expand=True, pady=15)

    tk.Label(panel, text="CITYNEX AI CHATBOT",
             font=("Arial", 18, "bold"),
             fg=BLUE, bg=PANEL).pack(anchor="w", pady=10)

    chat = tk.Text(
        panel,
        bg="#081525",
        fg=WHITE,
        font=("Arial", 11),
        wrap="word",
        height=15,
        bd=0,
        padx=12,
        pady=12
    )
    chat.pack(fill="both", expand=True, pady=10)

    chat.insert("end",
        "CITYNEX AI: Hello! Welcome to Smart City Assistant.\n"
        "How can I help you today?\n\n"
    )
    chat.config(state="disabled")

    entry = tk.Entry(
        panel,
        font=("Arial", 12),
        bg="#172B42",
        fg=WHITE,
        insertbackground=WHITE
    )
    entry.pack(fill="x", pady=10)

    def send_message():
        question = entry.get().strip().lower()

        if not question:
            return

        chat.config(state="normal")
        chat.insert("end", "YOU: " + entry.get() + "\n")

        if "traffic" in question:
            answer = "Our Traffic Management Module helps monitor traffic conditions."

        elif "pollution" in question or "air" in question:
            answer = "Our Pollution Monitor analyzes AQI, PM2.5 and PM10 readings."

        elif "water" in question:
            answer = "Our Water Management Module monitors tank levels and water usage."

        elif "electricity" in question or "energy" in question:
            answer = "Our Energy Module calculates electricity consumption and solar generation."

        elif "emergency" in question or "help" in question:
            answer = "For real emergencies in India, call 112. This demo cannot send emergency reports."

        elif "city" in question:
            answer = "CITYNEX AI is a Smart City Intelligence Management System."

        elif "hello" in question or "hi" in question:
            answer = "Hello! How can I help you with smart city management?"

        elif "your name" in question:
            answer = "I am CITYNEX AI Smart City Assistant."

        elif "thank" in question:
            answer = "You are welcome! Happy to help."

        else:
            answer = "I can help with traffic, pollution, water, energy and emergency information. Please ask a related question."

        chat.insert("end", "CITYNEX AI: " + answer + "\n\n")
        chat.config(state="disabled")
        chat.see("end")
        entry.delete(0, "end")

    buttons = tk.Frame(panel, bg=PANEL)
    buttons.pack(fill="x")

    tk.Button(
        buttons,
        text="SEND MESSAGE",
        bg=BLUE,
        fg=WHITE,
        font=("Arial", 10, "bold"),
        padx=20,
        pady=10,
        command=send_message
    ).pack(side="left")

    def clear_chat():
        chat.config(state="normal")
        chat.delete("1.0", "end")
        chat.insert("end", "CITYNEX AI: Chat cleared. Ask me anything about smart cities!\n\n")
        chat.config(state="disabled")

    tk.Button(
        buttons,
        text="CLEAR CHAT",
        bg="#D94A55",
        fg=WHITE,
        padx=20,
        pady=10,
        command=clear_chat
    ).pack(side="left", padx=10)

    entry.bind("<Return>", lambda event: send_message())
    entry.focus()
