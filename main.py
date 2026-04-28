import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import json
import os

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Password Generator")
        self.history_file = "history.json"
        
        self.length_var = tk.IntVar(value=12)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_letters = tk.BooleanVar(value=True)
        self.use_specials = tk.BooleanVar(value=True)

        self.setup_ui()
        self.load_history()

    def setup_ui(self):

        frame = ttk.Frame(self.root, padding="10")
        frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))


        ttk.Label(frame, text="Длина пароля:").grid(row=0, column=0, sticky=tk.W)
        self.slider = ttk.Scale(frame, from_=4, to=32, variable=self.length_var, orient=tk.HORIZONTAL)
        self.slider.grid(row=0, column=1, sticky=(tk.W, tk.E))
        ttk.Label(frame, textvariable=self.length_var).grid(row=0, column=2)

        ttk.Checkbutton(frame, text="Цифры", variable=self.use_digits).grid(row=1, column=0, sticky=tk.W)
        ttk.Checkbutton(frame, text="Буквы", variable=self.use_letters).grid(row=1, column=1, sticky=tk.W)
        ttk.Checkbutton(frame, text="Спецсимволы", variable=self.use_specials).grid(row=1, column=2, sticky=tk.W)

        self.gen_btn = ttk.Button(frame, text="Сгенерировать", command=self.generate_password)
        self.gen_btn.grid(row=2, column=0, columnspan=3, pady=10)

        self.password_entry = ttk.Entry(frame, font=("Helvetica", 12))
        self.password_entry.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E))


        ttk.Label(frame, text="История:").grid(row=4, column=0, sticky=tk.W, pady=(10,0))
        self.tree = ttk.Treeview(frame, columns=("password"), show="headings", height=5)
        self.tree.heading("password", text="Пароль")
        self.tree.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E))

    def generate_password(self):
        chars = ""
        if self.use_letters.get(): chars += string.ascii_letters
        if self.use_digits.get(): chars += string.digits
        if self.use_specials.get(): chars += string.punctuation

        if not chars:
            messagebox.showwarning("Ошибка", "Выберите хотя бы один тип символов!")
            return

        length = self.length_var.get()
        password = "".join(random.choice(chars) for _ in range(length))
        
        self.password_entry.delete(0, tk.END)
        self.password_entry.insert(0, password)
        self.save_to_history(password)

    def save_to_history(self, password):
        self.tree.insert("", 0, values=(password,))
        history = [self.tree.item(item)["values"][0] for item in self.tree.get_children()]
        with open(self.history_file, "w") as f:
            json.dump(history, f)

    def load_history(self):
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, "r") as f:
                    history = json.load(f)
                    for pwd in reversed(history):
                        self.tree.insert("", 0, values=(pwd,))
            except: pass

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()
