import tkinter as tk
from tkinter import ttk, messagebox
import math

class AdvancedCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Calculator")
        self.root.geometry("900x600")  # bigger window
        self.root.resizable(True, True)

        self.memory = 0

        # Themes
        self.current_theme = "Dark"
        self.themes = {
            "Dark": {"bg": "#333333", "fg": "white"},
            "Light": {"bg": "#f2f2f2", "fg": "black"},
            "Classic": {"bg": "#d9d9d9", "fg": "black"},
        }

        # History display
        self.history = tk.Text(root, height=3, width=60, bg="black", fg="white", font=("Arial", 14))
        self.history.grid(row=0, column=0, columnspan=5, padx=5, pady=5, sticky="nsew")

        # Entry display
        self.entry = tk.Entry(root, font=("Arial", 20), bd=5, relief="ridge", justify="right")
        self.entry.grid(row=1, column=0, columnspan=5, ipadx=8, ipady=15, padx=5, pady=5, sticky="nsew")

        # Button colors
        self.button_config = {
            "C": {"bg": "#f44336", "fg": "white"},
            "M+": {"bg": "#4CAF50", "fg": "white"},
            "M-": {"bg": "#4CAF50", "fg": "white"},
            "MR": {"bg": "#4CAF50", "fg": "white"},
            "MC": {"bg": "#4CAF50", "fg": "white"},
            "/": {"bg": "#ff9800", "fg": "white"},
            "*": {"bg": "#ff9800", "fg": "white"},
            "-": {"bg": "#ff9800", "fg": "white"},
            "+": {"bg": "#ff9800", "fg": "white"},
            "=": {"bg": "#4CAF50", "fg": "white"},
            "sqrt": {"bg": "#2196F3", "fg": "white"},
            "^": {"bg": "#2196F3", "fg": "white"},
            "%": {"bg": "#2196F3", "fg": "white"},
        }

        # Buttons (row, col, colspan)
        buttons = [
            ("C", 2, 0, 1), ("M+", 2, 1, 1), ("M-", 2, 2, 1), ("MR", 2, 3, 1), ("MC", 2, 4, 1),
            ("7", 3, 0, 1), ("8", 3, 1, 1), ("9", 3, 2, 1), ("/", 3, 3, 1), ("sqrt", 3, 4, 1),
            ("4", 4, 0, 1), ("5", 4, 1, 1), ("6", 4, 2, 1), ("*", 4, 3, 1), ("^", 4, 4, 1),
            ("1", 5, 0, 1), ("2", 5, 1, 1), ("3", 5, 2, 1), ("-", 5, 3, 1), ("%", 5, 4, 1),
            ("0", 6, 0, 2), (".", 6, 2, 1), ("+", 6, 3, 1), ("=", 6, 4, 1),
        ]

        for (text, row, col, colspan) in buttons:
            self.create_button(text, row, col, colspan)

        # Make grid expand properly
        for i in range(7):
            root.rowconfigure(i, weight=1)
        for j in range(5):
            root.columnconfigure(j, weight=1)

        # Theme selector
        theme_label = tk.Label(root, text="Theme", font=("Arial", 12))
        theme_label.grid(row=7, column=0, pady=10, sticky="w")

        self.theme_var = tk.StringVar(value=self.current_theme)
        theme_menu = ttk.Combobox(root, textvariable=self.theme_var, values=list(self.themes.keys()), state="readonly")
        theme_menu.grid(row=7, column=1, pady=10, sticky="we")
        theme_menu.bind("<<ComboboxSelected>>", self.change_theme)

        self.change_theme()

    def create_button(self, text, row, col, colspan):
        cfg = self.button_config.get(text, {"bg": "#555555", "fg": "white"})
        btn = tk.Button(self.root, text=text, bg=cfg["bg"], fg=cfg["fg"],
                        font=("Arial", 16), relief="ridge",
                        command=lambda t=text: self.on_button_click(t))
        btn.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky="nsew")

    def on_button_click(self, char):
        if char == "C":
            self.entry.delete(0, tk.END)
        elif char == "=":
            try:
                expr = self.entry.get()
                result = eval(expr)
                self.history.insert(tk.END, f"{expr} = {result}\n")
                self.history.see(tk.END)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            except Exception:
                messagebox.showerror("Error", "Invalid Expression")
        elif char == "sqrt":
            try:
                val = float(self.entry.get())
                result = math.sqrt(val)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            except Exception:
                messagebox.showerror("Error", "Invalid Input for sqrt")
        elif char == "^":
            self.entry.insert(tk.END, "**")
        elif char == "%":
            try:
                val = float(self.entry.get())
                result = val / 100
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            except Exception:
                messagebox.showerror("Error", "Invalid Input for %")
        elif char == "M+":
            try:
                self.memory += float(self.entry.get())
            except Exception:
                messagebox.showerror("Error", "Invalid Memory Operation")
        elif char == "M-":
            try:
                self.memory -= float(self.entry.get())
            except Exception:
                messagebox.showerror("Error", "Invalid Memory Operation")
        elif char == "MR":
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(self.memory))
        elif char == "MC":
            self.memory = 0
        else:
            self.entry.insert(tk.END, char)

    def change_theme(self, event=None):
        theme = self.theme_var.get()
        colors = self.themes[theme]
        self.root.configure(bg=colors["bg"])
        self.history.configure(bg=colors["bg"], fg=colors["fg"])
        self.entry.configure(bg="white", fg="black")

if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedCalculator(root)
    root.mainloop()
