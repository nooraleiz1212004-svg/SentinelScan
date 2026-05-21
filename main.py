import tkinter as tk
from tkinter import messagebox
import json
import port_scanner
import password_checker
import url_scanner
import sql_injection_detector
import history_manager
import report_generator
import random
import threading
import os

# =========================
# WINDOW SETUP
# =========================
window = tk.Tk()
window.title("SentinelScan")
window.geometry("900x600")
window.configure(bg="#050a08")

canvas = tk.Canvas(window, bg="#050a08", highlightthickness=0)
canvas.pack(fill="both", expand=True)

# =========================
# BACKGROUND EFFECTS 
# =========================
dots = []
def create_dots():
    for _ in range(60): dots.append([random.randint(0, 900), random.randint(0, 600)])

def animate():
    canvas.delete("dots")
    for d in dots:
        d[1] -= 1
        if d[1] < 0: d[1] = 600; d[0] = random.randint(0, 900)
        canvas.create_oval(d[0], d[1], d[0]+2, d[1]+2, fill="#00ff66", outline="", tags="dots")
    window.after(40, animate)

def grid():
    canvas.delete("grid")
    for i in range(0, 900, 30): canvas.create_line(i, 0, i, 600, fill="#062f1f", tags="grid")
    for j in range(0, 600, 30): canvas.create_line(0, j, 900, j, fill="#062f1f", tags="grid")

# =========================
# DATA & MANAGEMENT
# =========================
widgets = []
def clear_widgets():
    for w in widgets:
        try: w.destroy()
        except: pass
    widgets.clear()

def load_users():
    try:
        with open("users.json", "r") as f: return json.load(f)
    except: return {}

def save_users(users):
    with open("users.json", "w") as f: json.dump(users, f)

# =========================
# UI SCREENS (Login, Register, Dashboard, Tools)
# =========================
def login_screen():
    clear_widgets()
    canvas.delete("all")
    grid()
    canvas.create_text(450, 100, text="SENTINELSCAN LOGIN", fill="#00ff66", font=("Consolas", 26, "bold"))
    u = tk.Entry(window, font=("Consolas", 12))
    p = tk.Entry(window, show="*", font=("Consolas", 12))
    canvas.create_window(450, 200, window=u); canvas.create_window(450, 240, window=p)
    
    def login():
        users = load_users()
        if u.get() in users and users[u.get()] == p.get(): dashboard()
        else: messagebox.showerror("Error", "Invalid")
    def register():
        users = load_users()
        users[u.get()] = p.get()
        save_users(users); messagebox.showinfo("Success", "User Created!")
        
    b1 = tk.Button(window, text="Login", bg="#00ff66", command=login, width=20)
    b2 = tk.Button(window, text="Register", bg="#00cc55", command=register, width=20)
    widgets.extend([u, p, b1, b2])
    canvas.create_window(450, 300, window=b1); canvas.create_window(450, 350, window=b2)

def dashboard():
    clear_widgets()
    canvas.delete("all")
    grid()
    canvas.create_text(450, 50, text="DASHBOARD", fill="#00ff66", font=("Consolas", 24, "bold"))
    items = [("PORT SCAN", port_scanner_ui),
        ("PASSWORD", password_checker_ui),
        ("URL SCAN", url_scanner_ui),
        ("SQL SCAN", sql_scanner_ui),
        ("HISTORY", show_history_ui),
        ("REPORT", show_report_ui),
        ("LOGOUT", login_screen)]
    for i, (text, cmd) in enumerate(items):
        btn = tk.Button(window, text=text, bg="#00ff66", width=25, font=("Consolas", 10, "bold"), command=cmd)
        widgets.append(btn); canvas.create_window(450, 120 + i*60, window=btn)

def port_scanner_ui():
    clear_widgets(); canvas.delete("all"); grid()
    e = tk.Entry(window, font=("Consolas", 14), width=30)
    res = tk.Text(window, height=10, width=50, bg="black", fg="#00ff66")
    def scan():
        data = port_scanner.run_scan(e.get())
        res.insert(tk.END, str(data)); history_manager.save_history("User", "Port Scan", str(data))
    btn = tk.Button(window, text="SCAN", bg="#00ff66", command=scan, width=20)
    back = tk.Button(window, text="BACK", bg="#ff0044", fg="white", command=dashboard, width=20)
    widgets.extend([e, res, btn, back])
    canvas.create_window(450, 100, window=e); canvas.create_window(450, 150, window=btn); canvas.create_window(450, 350, window=res); canvas.create_window(450, 550, window=back)

def password_checker_ui():
    clear_widgets(); canvas.delete("all"); grid()


    e = tk.Entry(window, show="*", font=("Consolas", 14), width=30)
    res = tk.Label(window, text="Result here", bg="black", fg="#00ff66", font=("Consolas", 12))


    def check():
        result = password_checker.check_strength(e.get())
        res.config(text=result)
        history_manager.save_history("User", "Password Check", result)


    btn= tk.Button(window, text="CHECK", bg="#00ff66", command=check, width=20)
    back = tk.Button(window, text="BACK", bg="#ff0044", fg="white", command=dashboard, width=20)


    widgets.extend([e, res, btn, back])


    canvas.create_window(450, 100, window=e);
    canvas.create_window(450, 150, window=btn);
    canvas.create_window(450, 300, window=res);
    canvas.create_window(450, 550, window=back)

def url_scanner_ui():
    clear_widgets(); canvas.delete("all"); grid()


    e = tk.Entry(window, font=("Consolas", 14), width=30)


    def scan():
        result = url_scanner.check_url(e.get())
        messagebox.showinfo("Result", result)
        history_manager.save_history("User", "URL Scan", result)


    btn= tk.Button(window, text="SCAN URL", bg="#00ff66", command=scan, width=20)
    back = tk.Button(window, text="BACK", bg="#ff0044", fg="white", command=dashboard, width=20)


    widgets.extend([e, btn, back])


    canvas.create_window(450, 100, window=e);
    canvas.create_window(450, 150, window=btn);
    canvas.create_window(450, 550, window=back)

def sql_scanner_ui():
    clear_widgets(); canvas.delete("all"); grid()


    e = tk.Entry(window, font=("Consolas", 14), width=30)


    def scan():
     if sql_injection_detector.is_sql_injection(e.get()):
        result = "SQL Injection Detected"
        messagebox.showwarning("Alert", result)
     else:
        result = "No SQL Injection Found"
        messagebox.showinfo("Safe", result)


     history_manager.save_history("User", "SQL Scan", result)


    btn = tk.Button(window, text="SCAN SQL", bg="#00ff66", command=scan, width=20)
    back = tk.Button(window, text="BACK", bg="#ff0044", fg="white", command=dashboard, width=20)


    widgets.extend([e, btn, back])


    canvas.create_window(450, 100, window=e);
    canvas.create_window(450, 150, window=btn);
    canvas.create_window(450, 550, window=back)

def show_history_ui():
    clear_widgets(); canvas.delete("all"); grid()
    ht = tk.Text(window, height=20, width=70, bg="black", fg="#00ff66")
    if os.path.exists("scan_history.json"):
        with open("scan_history.json", "r") as f: ht.insert(tk.END, f.read())
    back = tk.Button(window, text="BACK", bg="#ff0044", fg="white", command=dashboard, width=20)
    widgets.extend([ht, back])
    canvas.create_window(450, 300, window=ht); canvas.create_window(450, 550, window=back)

def show_report_ui():
    clear_widgets()
    canvas.delete("all")
    grid()

    report_box = tk.Text(window, height=20, width=75, bg="black", fg="#00ff66", font=("Consolas", 10))

    findings = []

    if os.path.exists("scan_history.json"):
        with open("scan_history.json", "r") as f:
            try:
                history = json.load(f)
                for item in history:
                    findings.append(f"{item['action']} -> {item['result']}")
            except:
                findings.append("No scan data available.")

    report = report_generator.generate_report("System Scan", findings)
    report_box.insert(tk.END, report)

    back = tk.Button(window, text="BACK", bg="#ff0044", fg="white", command=dashboard, width=20)

    widgets.extend([report_box, back])

    canvas.create_window(450, 280, window=report_box)
    canvas.create_window(450, 550, window=back)
# =========================
# START
# =========================
create_dots()
animate()
login_screen()
window.mainloop()