"""Jarvis ki window: animated circle + chat log + type karke command dene ka box.

Chalane ke liye:  python gui.py
"""
import math
import queue
import threading
import tkinter as tk

import events
from main import run_assistant
from commands import process_command

# ===== Rang =====
BG = "#0f1420"
PANEL = "#171e2e"
TEXT = "#e6e9f0"
MUTED = "#8a93a6"

STATES = {
    #            rang        status text                         size  speed
    "waiting":   ("#3a7bd5", "Say \"Jarvis\" to wake me up",     4,    1.5),
    "listening": ("#2ecc71", "Listening...",                     10,   5.0),
    "thinking":  ("#f1c40f", "Thinking...",                      3,    3.0),
    "speaking":  ("#9b59b6", "Speaking...",                      12,   9.0),
}


def blend(color1, color2, f):
    """color1 se color2 ki taraf f (0 se 1) hissa mix karo."""
    c1 = [int(color1[i:i + 2], 16) for i in (1, 3, 5)]
    c2 = [int(color2[i:i + 2], 16) for i in (1, 3, 5)]
    mixed = [round(a + (b - a) * f) for a, b in zip(c1, c2)]
    return "#{:02x}{:02x}{:02x}".format(*mixed)


class JarvisGUI:
    def __init__(self, root):
        self.root = root
        self.state = "waiting"
        self.t = 0.0

        root.title("Jarvis")
        root.geometry("440x680")
        root.minsize(380, 560)
        root.configure(bg=BG)

        tk.Label(root, text="J A R V I S", font=("Segoe UI", 16, "bold"),
                 fg=TEXT, bg=BG).pack(pady=(16, 0))

        # Animated circle
        self.canvas = tk.Canvas(root, width=440, height=260, bg=BG, highlightthickness=0)
        self.canvas.pack()

        self.status = tk.Label(root, text="", font=("Segoe UI", 11), fg=MUTED, bg=BG)
        self.status.pack(pady=(0, 10))

        # Chat log
        chat_frame = tk.Frame(root, bg=PANEL)
        chat_frame.pack(fill="both", expand=True, padx=16)
        self.chat = tk.Text(chat_frame, bg=PANEL, fg=TEXT, font=("Segoe UI", 10),
                            wrap="word", relief="flat", padx=12, pady=10,
                            state="disabled", cursor="arrow")
        scroll = tk.Scrollbar(chat_frame, command=self.chat.yview)
        self.chat.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.chat.pack(side="left", fill="both", expand=True)
        self.chat.tag_configure("user", foreground="#7fd3ff", justify="right",
                                spacing1=6, spacing3=2)
        self.chat.tag_configure("jarvis", foreground=TEXT, justify="left",
                                spacing1=6, spacing3=2)
        self.chat.tag_configure("who", font=("Segoe UI", 8, "bold"), foreground=MUTED)

        # Type karke command (mic kharab ho ya shor ho tab kaam aata hai)
        input_frame = tk.Frame(root, bg=BG)
        input_frame.pack(fill="x", padx=16, pady=14)
        self.entry = tk.Entry(input_frame, bg=PANEL, fg=TEXT, insertbackground=TEXT,
                              font=("Segoe UI", 11), relief="flat")
        self.entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 8))
        self.entry.bind("<Return>", self.send_typed)
        tk.Button(input_frame, text="Send", command=self.send_typed, bg="#3a7bd5",
                  fg="white", activebackground="#2f66b3", activeforeground="white",
                  relief="flat", font=("Segoe UI", 10, "bold"), padx=14).pack(side="right")

        self.set_state("waiting")
        self.poll_events()
        self.animate()

    # ----- Voice thread se aaye messages -----
    def poll_events(self):
        try:
            while True:
                kind, data = events.messages.get_nowait()
                if kind == "state":
                    self.set_state(data)
                elif kind in ("user", "jarvis"):
                    self.add_message(kind, data)
        except queue.Empty:
            pass
        self.root.after(50, self.poll_events)

    def set_state(self, state):
        if state in STATES:
            self.state = state
            self.status.config(text=STATES[state][1], fg=STATES[state][0])

    def add_message(self, who, text):
        label = "You" if who == "user" else "Jarvis"
        self.chat.configure(state="normal")
        self.chat.insert("end", label + "\n", (who, "who"))
        self.chat.insert("end", text + "\n", who)
        self.chat.configure(state="disabled")
        self.chat.see("end")

    def send_typed(self, event=None):
        text = self.entry.get().strip()
        if not text:
            return
        self.entry.delete(0, "end")
        self.add_message("user", text)
        # Alag thread mein chalao taaki window na atke
        threading.Thread(target=self.run_typed, args=(text.lower(),), daemon=True).start()

    @staticmethod
    def run_typed(command):
        process_command(command)
        events.set_state("waiting")   # kaam khatam, circle wapas neela

    # ----- Animation (~30 frames per second) -----
    def animate(self):
        self.t += 0.033
        color, _, size, speed = STATES[self.state]
        c = self.canvas
        c.delete("all")
        cx, cy, base = 220, 130, 62
        r = base + size * math.sin(self.t * speed)

        # Glow: bahar ki taraf fade hote rings
        for i in range(6, 0, -1):
            rr = r + i * 9
            c.create_oval(cx - rr, cy - rr, cx + rr, cy + rr, outline="",
                          fill=blend(color, BG, 0.55 + i * 0.07))

        # Main circle + chamakta beech ka hissa
        c.create_oval(cx - r, cy - r, cx + r, cy + r, fill=color, outline="")
        ir = r * 0.55
        c.create_oval(cx - ir, cy - ir, cx + ir, cy + ir, outline="",
                      fill=blend(color, "#ffffff", 0.25))

        # Soch raha hai to ghoomta hua arc
        if self.state == "thinking":
            ar = r + 16
            c.create_arc(cx - ar, cy - ar, cx + ar, cy + ar, start=(self.t * 220) % 360,
                         extent=100, style="arc", outline=color, width=4)

        self.root.after(33, self.animate)


def main():
    root = tk.Tk()
    JarvisGUI(root)
    # Voice loop background mein; window band karte hi ye bhi band (daemon)
    threading.Thread(target=run_assistant, daemon=True).start()
    root.mainloop()


if __name__ == "__main__":
    main()