import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import sqlite3
import os
import hashlib
from registration import RegistrationForm
from d1 import RMS  # Import your dashboard class directly


class LoginForm:
    def __init__(self, root):
        self.root = root
        self.root.title("User Login")
        self.root.geometry("1275x640+0+0")
        self.root.resizable(False, False)

        # ===== Load background image safely =====
        img_path = os.path.join(os.path.dirname(__file__), "images", "bg.png")
        try:
            bg_img = Image.open(img_path).resize((1275, 640), Image.Resampling.LANCZOS)
            self.bg_photo = ImageTk.PhotoImage(bg_img)
        except FileNotFoundError:
            messagebox.showerror("Error", f"Background image not found at:\n{img_path}")
            self.root.destroy()
            return

        # Background label FIRST
        bg_label = tk.Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Footer LAST so it stays visible
        footer = tk.Label(self.root, text="SAD - Student Assessment Dashboard\nContact: 918707393742",
                          font=("goudy old style", 12), bg="#262626", fg="white")
        footer.pack(side=tk.BOTTOM, fill=tk.X)

        # ===== Login Frame =====
        login_frame = tk.Frame(self.root, bg="#fdfdfd", bd=4, relief="ridge")
        login_frame.place(x=450, y=150, width=400, height=300)

        tk.Label(login_frame, text="Login", font=("Times New Roman", 22, "bold"), bg="#fdfdfd", fg="#0b4f6c").pack(pady=20)

        self.email = tk.StringVar()
        self.password = tk.StringVar()

        tk.Label(login_frame, text="Email", font=("Times New Roman", 17, "bold"), bg="#fdfdfd").pack(pady=(5, 0))
        tk.Entry(login_frame, textvariable=self.email, font=("Times New Roman", 17),
                 bg="#e6f7ff", bd=2, relief="groove").pack(fill="x", padx=20, pady=5)

        tk.Label(login_frame, text="Password", font=("Times New Roman", 17, "bold"), bg="#fdfdfd").pack(pady=(5, 0))
        tk.Entry(login_frame, textvariable=self.password, font=("Times New Roman", 17), show='*',
                 bg="#ffe6e6", bd=2, relief="groove").pack(fill="x", padx=20, pady=5)

        tk.Button(login_frame, text="Login", font=("Times New Roman", 14, "bold"), bg="#007bff", fg="white",
                  activebackground="#0056b3", cursor="hand2", command=self.login_user).place(x=80, y=240)

        tk.Button(login_frame, text="Register Now", font=("Times New Roman", 14, "bold"), bg="#007bff", fg="white",
                  activebackground="#0056b3", cursor="hand2", command=self.register).place(x=200, y=240)

    # ===== Hash password securely =====
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    # ===== Login function =====
    def login_user(self):
        email = self.email.get().strip()
        pwd = self.password.get()

        if not email or not pwd:
            messagebox.showerror("Error", "Both email and password are required.")
            return

        

        try:
            conn = sqlite3.connect("rms.db")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE email = ? AND password = ?", (email, pwd))
            result = cursor.fetchone()
            conn.close()

            if result:
                messagebox.showinfo("Success", f"Welcome {result[1]}!")
                self.root.destroy()
                # Directly load dashboard without restarting Python
                root_dash = tk.Tk()
                RMS(root_dash)  # Your dashboard class from d1.py
                root_dash.mainloop()
            else:
                messagebox.showerror("Error", "Invalid email or password.")
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred: {e}")

    # ===== Open registration form =====
    def register(self):
        self.root.destroy()
        root_reg = tk.Tk()
        RegistrationForm(root_reg)
        root_reg.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    LoginForm(root)
    root.mainloop()
