import tkinter as tk
from tkinter import ttk
import string
import math

# -------------------------------
# Password Evaluation Functions
# -------------------------------

def calculate_entropy(password):
    pool = 0

    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)

    if pool == 0:
        return 0

    return round(len(password) * math.log2(pool), 1)


def evaluate_password():
    password = password_entry.get()

    score = 0
    suggestions = []

    length = len(password)

    if length >= 12:
        score += 25
    else:
        suggestions.append("Use at least 12 characters.")

    if any(c.islower() for c in password):
        score += 15
    else:
        suggestions.append("Add lowercase letters.")

    if any(c.isupper() for c in password):
        score += 15
    else:
        suggestions.append("Add uppercase letters.")

    if any(c.isdigit() for c in password):
        score += 15
    else:
        suggestions.append("Add numbers.")

    if any(c in string.punctuation for c in password):
        score += 20
    else:
        suggestions.append("Add special characters.")

    if length >= 20:
        score += 10

    entropy = calculate_entropy(password)

    if score >= 90:
        rating = "Excellent"
        color = "green"
    elif score >= 75:
        rating = "Strong"
        color = "lime green"
    elif score >= 50:
        rating = "Moderate"
        color = "orange"
    else:
        rating = "Weak"
        color = "red"

    score_label.config(text=f"Score: {score}/100")
    entropy_label.config(text=f"Entropy: {entropy} bits")
    rating_label.config(text=f"Strength: {rating}", fg=color)

    progress["value"] = score

    results = ""

    results += f"Length: {length}\n"
    results += f"Uppercase: {'Yes' if any(c.isupper() for c in password) else 'No'}\n"
    results += f"Lowercase: {'Yes' if any(c.islower() for c in password) else 'No'}\n"
    results += f"Numbers: {'Yes' if any(c.isdigit() for c in password) else 'No'}\n"
    results += f"Symbols: {'Yes' if any(c in string.punctuation for c in password) else 'No'}\n\n"

    if suggestions:
        results += "Suggestions:\n"
        for item in suggestions:
            results += f"• {item}\n"
    else:
        results += "Excellent password!"

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, results)
    output_box.config(state="disabled")


def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show")


# -------------------------------
# GUI
# -------------------------------

root = tk.Tk()
root.title("Password Audit Tool")
root.geometry("600x500")
root.resizable(False, False)

title = tk.Label(root, text="Password Audit Tool",
                 font=("Segoe UI", 18, "bold"))
title.pack(pady=15)

password_entry = tk.Entry(root, font=("Consolas", 14),
                          width=35, show="*")
password_entry.pack(pady=5)

button_frame = tk.Frame(root)
button_frame.pack()

check_button = tk.Button(button_frame,
                         text="Check Password",
                         command=evaluate_password)
check_button.grid(row=0, column=0, padx=5)

show_button = tk.Button(button_frame,
                        text="Show",
                        command=toggle_password)
show_button.grid(row=0, column=1, padx=5)

progress = ttk.Progressbar(root,
                           orient="horizontal",
                           length=400,
                           mode="determinate",
                           maximum=100)

progress.pack(pady=15)

score_label = tk.Label(root,
                       text="Score: 0/100",
                       font=("Segoe UI", 12))
score_label.pack()

entropy_label = tk.Label(root,
                         text="Entropy: 0 bits",
                         font=("Segoe UI", 12))
entropy_label.pack()

rating_label = tk.Label(root,
                        text="Strength:",
                        font=("Segoe UI", 14, "bold"))
rating_label.pack(pady=10)

output_box = tk.Text(root,
                     height=12,
                     width=60,
                     state="disabled",
                     font=("Consolas", 10))

output_box.pack(pady=10)

root.mainloop()