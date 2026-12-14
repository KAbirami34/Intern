
import tkinter as tk
from tkinter import messagebox
import backend

def open_login():

    window = tk.Toplevel()
    window.title("Login Form")
    window.geometry("400x300")

    tk.Label(window, text="LOGIN FORM",
             font=("Arial", 18)).pack(pady=20)

    tk.Label(window, text="Username").pack()
    e1 = tk.Entry(window)
    e1.pack()

    tk.Label(window, text="Password").pack()
    e2 = tk.Entry(window, show="*")
    e2.pack()

    def login():
        username = e1.get()
        password = e2.get()

        if not username or not password:
            messagebox.showerror("Error", "Fill all fields")
        else:
            result = backend.login_user(username, password)

            if result:
                messagebox.showinfo("Success", "Login Successful!")
            else:
                messagebox.showerror("Error", "Invalid Username or Password")

    tk.Button(window, text="Login",
              command=login).pack(pady=20)
