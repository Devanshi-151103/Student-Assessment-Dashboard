import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import sqlite3
import os

class RegistrationForm:
    def __init__(self, root):
        self.root = root
        self.root.title("User Registration")
        self.root.geometry("1275x640+0+0")
        self.root.resizable(False, False)

        # Load background image
        self.bg_image = Image.open("images/bg.png")
        self.bg_image = self.bg_image.resize((1200, 600), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)

        # Background Label
        bg_label = tk.Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Frame for form
        form_frame = tk.Frame(self.root, bg="#f9f9f9", bd=4, relief="ridge")
        form_frame.place(x=450, y=50, width=400, height=500)

        # Form Title
        tk.Label(form_frame, text="Register", font=("Times New Roman", 22, "bold"), bg="#f9f9f9", fg="#0b4f6c").pack(pady=15)

        # Variables
        self.first_name = tk.StringVar()
        self.last_name = tk.StringVar()
        self.email = tk.StringVar()
        self.contact = tk.StringVar()
        self.password = tk.StringVar()
        self.confirm_password = tk.StringVar()

        # Form fields
        self.create_entry(form_frame, "First Name", self.first_name, "#e6f7ff")
        self.create_entry(form_frame, "Last Name", self.last_name, "#e6ffe6")
        self.create_entry(form_frame, "Email", self.email, "#fff0f5")
        self.create_entry(form_frame, "Contact", self.contact, "#ffffe6")
        self.create_entry(form_frame, "Password", self.password, "#ffe6e6", show="*")
        self.create_entry(form_frame, "Confirm Password", self.confirm_password, "#ffe6f7", show="*")

        # Register Button
        tk.Button(form_frame, text="Register", font=("Times New Roman", 14, "bold"), bg="#28a745", fg="white",
                  activebackground="#218838", activeforeground="white", cursor="hand2",
                  command=self.register_user).pack(pady=15, ipadx=10, ipady=2)

        # Setup database
        self.setup_database()

    def create_entry(self, parent, label, var, bg_color, show=None):
        tk.Label(parent, text=label, font=("Times New Roman", 12, "bold"), bg="#f9f9f9", anchor="w").pack(fill="x", padx=20, pady=(5, 0))
        tk.Entry(parent, textvariable=var, font=("Times New Roman", 12), bg=bg_color, bd=2, relief="groove", show=show).pack(fill="x", padx=20, pady=2)

    def setup_database(self):
        self.conn = sqlite3.connect("rms.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                contact TEXT NOT NULL,
                password TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def register_user(self):
        fname = self.first_name.get().strip()
        lname = self.last_name.get().strip()
        email = self.email.get().strip()
        contact = self.contact.get().strip()
        pwd = self.password.get()
        conf_pwd = self.confirm_password.get()

        if not all([fname, lname, email, contact, pwd, conf_pwd]):
            messagebox.showerror("Error", "All fields are required.")
            return

        if pwd != conf_pwd:
            messagebox.showerror("Error", "Passwords do not match.")
            return

        try:
            self.cursor.execute("""
                INSERT INTO users (first_name, last_name, email, contact, password)
                VALUES (?, ?, ?, ?, ?)
            """, (fname, lname, email, contact, pwd))
            self.conn.commit()
            messagebox.showinfo("Success", f"User {fname} registered successfully!")
            self.clear_fields()
            self.root.destroy()
            os.system("python login.py")
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Email already exists.")

    def clear_fields(self):
        self.first_name.set("")
        self.last_name.set("")
        self.email.set("")
        self.contact.set("")
        self.password.set("")
        self.confirm_password.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = RegistrationForm(root)
    root.mainloop()
