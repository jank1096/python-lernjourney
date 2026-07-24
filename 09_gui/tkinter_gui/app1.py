import tkinter as tk
from tkinter import messagebox

def login():

    if name_entry.get() in ["admin","Admin","root"]:
        if password_entry.get() in ["passwd","toor"]:
            messagebox.showinfo("Login","You have successfully loged in.",icon='info')
    else:
        messagebox.showerror("Error!","Access denied!",icon='error')

root = tk.Tk()
root.title("My App!")
root.geometry("700x500")

#frame_uname = tk.Frame(root)

tk.Label(root, text="Username:", bg="red", fg="white").pack(fill=tk.X, padx=10, ipadx=20, anchor="n")
name_entry = tk.Entry(root)
name_entry.pack(anchor="n")

#frame_uname.pack(side=tk.TOP)

#frame_passwd = tk.Frame() 

tk.Label(root, text="Password:", bg="green").pack( pady=5, ipady=5,side=tk.LEFT, anchor='nw')
password_entry = tk.Entry(root)
password_entry.pack(anchor="nw", pady=10)

#frame_passwd.pack(side=tk.LEFT)

signin_btn = tk.Button(root, text="Signin", command=login)
signin_btn.pack(side=tk.RIGHT)


tk.Label(root, text="Status:", bg="green").pack(side=tk.BOTTOM)

root.mainloop()