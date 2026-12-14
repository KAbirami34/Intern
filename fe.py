
from tkinter import *
import register
import login

root = Tk()
root.title("Home Page")
root.geometry("600x400")

title = Label(root, text="WELCOME TO HOME PAGE",
              font=("Arial", 20))

title.place(relx=0.5, rely=0.3, anchor="center")

register_btn = Button(root, text="Register",
                      command=register.open_register)

register_btn.place(relx=0.5, rely=0.5, anchor="center")

login_btn = Button(root, text="Login",
                   command=login.open_login)

login_btn.place(relx=0.5, rely=0.65, anchor="center")

root.mainloop()
