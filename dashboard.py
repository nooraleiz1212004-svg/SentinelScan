import tkinter as tk
from tkinter import messagebox
import re

# =========================
# DASHBOARD SYSTEM
# =========================
def open_dashboard(username):

    dash = tk.Tk()
    dash.title("SentinelScan Cyber Security System")

    dash.state("zoomed")
    dash.resizable(True, True)

    dash.configure(bg="#020403")

    # =========================
    # LEFT SIDEBAR
    # =========================
    sidebar = tk.Frame(dash, bg="#030a06", width=220)
    sidebar.pack(side="left", fill="y")

    # =========================
    # MAIN AREA
    # =========================
    main = tk.Frame(dash, bg="#020403")
    main.pack(side="right", expand=True, fill="both")

    # =========================
    # TITLE
    # =========================
    title = tk.Label(
        main,
        text=f"Welcome {username}",
        font=("Segoe UI", 22, "bold"),
        bg="#020403",
        fg="#00ff66"
    )
    title.pack(pady=20)

    subtitle = tk.Label(
        main,
        text="SentinelScan Cyber Security Dashboard",
        font=("Consolas", 11),
        bg="#020403",
        fg="gray"
    )
    subtitle.pack()

    # =========================
    # CLEAR SCREEN FUNCTION
    # =========================
    def clear():
        for w in main.winfo_children():
            w.destroy()

    # =========================
    # PORT SCANNER
    # =========================
    def port_scanner():
        clear()

        tk.Label(main, text="PORT SCANNER",
                 font=("Segoe UI", 18, "bold"),
                 bg="#020403", fg="#00ff66").pack(pady=15)

        entry = tk.Entry(main, width=35,
                         bg="#0a0f0c",
                         fg="#00ff66",
                         insertbackground="green",
                         font=("Consolas", 12))
        entry.pack(pady=10)

        def scan():
            ip = entry.get()
            messagebox.showinfo("Scan", f"Scanning {ip}...\n(Open ports simulation)")

        tk.Button(main,
                  text="SCAN",
                  command=scan,
                  bg="#00ff66",
                  fg="black",
                  font=("Segoe UI", 11, "bold"),
                  bd=0,
                  activebackground="#33ff88",
                  cursor="hand2",
                  padx=20,
                  pady=8,
                  highlightthickness=2,
                  highlightbackground="#00ff66"
                  ).pack(pady=10)

    # =========================
    # PASSWORD CHECKER
    # =========================
    def password_checker():
        clear()

        tk.Label(main, text="PASSWORD CHECKER",
                 font=("Segoe UI", 18, "bold"),
                 bg="#020403", fg="#00ff66").pack(pady=15)

        entry = tk.Entry(main, width=35,
                         bg="#0a0f0c",
                         fg="#00ff66",
                         insertbackground="green",
                         font=("Consolas", 12),
                         show="*")
        entry.pack(pady=10)

        def check():
            p = entry.get()

            if len(p) < 6:
                result = "Weak ❌"
            elif len(p) < 10:
                result = "Medium ⚠️"
            else:
                result = "Strong 🔐"

            messagebox.showinfo("Result", result)

        tk.Button(main,
                  text="CHECK",
                  command=check,
                  bg="#00ff66",
                  fg="black",
                  font=("Segoe UI", 11, "bold"),
                  bd=0,
                  activebackground="#33ff88",
                  cursor="hand2",
                  padx=20,
                  pady=8,
                  highlightthickness=2,
                  highlightbackground="#00ff66"
                  ).pack(pady=10)

    # =========================
    # URL SCANNER 
    # =========================
    def url_scanner():
        clear()

        tk.Label(main, text="URL SCANNER",
                 font=("Segoe UI", 18, "bold"),
                 bg="#020403", fg="#00ff66").pack(pady=15)

        entry = tk.Entry(main, width=40,
                         bg="#0a0f0c",
                         fg="#00ff66",
                         insertbackground="green",
                         font=("Consolas", 12))
        entry.pack(pady=10)

        def check_url():
            url = entry.get()

            if "@" in url or "login" in url or "verify" in url:
                result = "Suspicious URL ⚠️"
            elif not re.match(r"https?://", url):
                result = "Invalid URL ❌"
            else:
                result = "Safe URL ✅"

            messagebox.showinfo("URL Result", result)

        tk.Button(main,
                  text="ANALYZE",
                  command=check_url,
                  bg="#00ff66",
                  fg="black",
                  font=("Segoe UI", 11, "bold"),
                  bd=0,
                  activebackground="#33ff88",
                  cursor="hand2",
                  padx=20,
                  pady=8,
                  highlightthickness=2,
                  highlightbackground="#00ff66"
                  ).pack(pady=10)

    # =========================
    # BUTTON STYLE 
    # =========================
    def make_btn(text, command):
        return tk.Button(
            sidebar,
            text=text,
            command=command,
            bg="#00ff66",
            fg="black",
            font=("Segoe UI", 10, "bold"),
            bd=0,
            relief="flat",
            activebackground="#33ff88",
            activeforeground="black",
            cursor="hand2",
            padx=10,
            pady=10,
            highlightthickness=2,
            highlightbackground="#00ff66"
        )

    # =========================
    # SIDEBAR BUTTONS
    # =========================
    tk.Label(sidebar,
             text="SENTINELSCAN",
             bg="#030a06",
             fg="#00ff66",
             font=("Segoe UI", 14, "bold")).pack(pady=20)

    make_btn("HOME", lambda: open_dashboard(username)).pack(pady=10)
    make_btn("PORT SCANNER", port_scanner).pack(pady=10)
    make_btn("PASSWORD CHECK", password_checker).pack(pady=10)
    make_btn("URL SCANNER", url_scanner).pack(pady=10)

    tk.Button(sidebar,
              text="EXIT",
              command=dash.destroy,
              bg="#111",
              fg="#00ff66",
              font=("Segoe UI", 10, "bold"),
              bd=0,
              cursor="hand2",
              pady=10,
              highlightthickness=2,
              highlightbackground="#00ff66"
              ).pack(pady=40)

    dash.mainloop()