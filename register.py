import tkinter as tk
from tkinter import messagebox
import backend

def open_register():

    window = tk.Toplevel()
    window.title("Registration Form")
    window.geometry("400x400")

    tk.Label(window, text="REGISTRATION FORM",
             font=("Arial", 18)).pack(pady=20)

    tk.Label(window, text="Username").pack()
    e1 = tk.Entry(window)
    e1.pack()

    tk.Label(window, text="Email").pack()
    e2 = tk.Entry(window)
    e2.pack()

    tk.Label(window, text="Password").pack()
    e3 = tk.Entry(window, show="*")
    e3.pack()

    tk.Label(window, text="Confirm Password").pack()
    e4 = tk.Entry(window, show="*")
    e4.pack()

    def register():
        username = e1.get()
        email = e2.get()
        password = e3.get()
        confirm = e4.get()

        if not username or not email or not password or not confirm:
            messagebox.showerror("Error", "Fill all fields")
        elif password != confirm:
            messagebox.showerror("Error", "Password mismatch")
        else:
            result = backend.register_user(
                username, email, password
            )

            if result:
                messagebox.showinfo("Success", "Registered Successfully")
                window.destroy()
            else:
                messagebox.showerror("Error", "Username already exists")

    tk.Button(window, text="Register",
              command=register).pack(pady=20)
