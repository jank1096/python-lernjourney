import tkinter as tk
from tkinter import messagebox,ttk, filedialog

import time

def login(event=None):

    if name_entry.get() in ["admin","Admin","root"]:
        if passwd_entry.get() in ["passwd","toor"]:
            messagebox.showinfo("Login","You have successfully loged in.",icon='info')
            open_liste_window()
    else:
        messagebox.showerror("Error!","Access denied!",icon='error')



def open_liste_window():
    def add_item():
        if "," in element_entry.get():
            for e in element_entry.get().split(","):
                lb.insert(tk.END,e)
        else:
            lb.insert(tk.END,element_entry.get())

    liste_window = tk.Toplevel(root)
    liste_window.title("To-Do List")
    liste_window.resizable(False,False)

    element_entry = tk.Entry(liste_window)
    element_entry.grid(row=0)
    add_btn = tk.Button(liste_window,text="Add", command=add_item)
    add_btn.grid(row=0, column=1)

    scrollbar =tk.Scrollbar(liste_window, orient="vertical")
    scrollbar.grid(row=0, column=2, rowspan=4, sticky="ns")
    
    lb = tk.Listbox(liste_window, yscrollcommand=scrollbar.set)
    lb.grid(row=1, columnspan=2)
    scrollbar.config(command=lb.yview)

def exitCommand():
    root.destroy()

def start_progress():
    progress.start()
    for i in range(101):
        time.sleep(0.05)
        progress['value'] = i
        root.update_idletasks()
        if progress["value"] == 100:
            root.quit()
    progress.stop()

custom_font = ("Arial",16)
root = tk.Tk()

tk.Label(root, text="Username:",font=custom_font).grid(row=0, pady=10,padx=5)
name_entry = tk.Entry(root)
name_entry.grid(row=0, column=1, pady=10, padx=5)
name_entry.focus()

tk.Label(root, text="Password:", font=custom_font).grid(row=1, sticky=tk.W, pady=10, padx=5)
passwd_entry = tk.Entry(root)
passwd_entry.grid(row=1, column=1, pady=10, padx=5)

signin_btn = tk.Button(root, text="Signin", command=login)
signin_btn.grid(row=2, column=1, sticky=tk.E)

signin_btn.bind('<Return>',login)

panel_var = tk.IntVar()

tk.Radiobutton(root, text="Dashboard", variable=panel_var, value="dashboard").grid(row=3)
tk.Radiobutton(root, text="Admin Panel", variable=panel_var, value="adminPanel").grid(row=3, column=1)

menu_bar = tk.Menu(root)

filemenu = tk.Menu(menu_bar, tearoff=0)

filemenu.add_command(label="New")
filemenu.add_command(label="Open")
filemenu.add_command(label="Save")
filemenu.add_separator()
filemenu.add_command(label="Exit", command=exitCommand)

menu_bar.add_cascade(label="File", menu= filemenu)
root.config(menu=menu_bar)

combobox = ttk.Combobox(root,values=["Male","Female","None"], state="readonly")
combobox.grid(row=4)
combobox.set("Male")

cb_btn = tk.Button(root, text="Get CB!", command= lambda : print(combobox.get()))
cb_btn.grid(row=4, column=1)

scaleLbl = tk.Label(root)
scaleLbl.grid(row=5, column=2)
scale = tk.Scale(root, from_=0, to=100, orient="horizontal", command= lambda value : scaleLbl.config(text=f"{value}"))
scale.grid(row=5, columnspan=2)

progress = ttk.Progressbar(root, orient="horizontal", length=200)
progress.grid(row=6, columnspan=2)

prog_btn = tk.Button(root, text="Progress", command=start_progress)
prog_btn.grid(row=6, column=3)

spinbox = tk.Spinbox(root, from_=1, to=10)
spinbox.grid(row=7)

txt = tk.Text(root, height=10, width=40)
txt.grid(row=8, columnspan=3)

def open_file():
    file_path = filedialog.askopenfilename(title="Open Text File", initialdir="/", filetypes=(("Text File","*.txt"),("CSV","*.csv"))) 
    print(file_path) 
    try:
       with open(file_path, "r") as f:
           content = f.read()
           txt.insert("1.0",content)
    except Exception as e:
       print(e)
    save_path = filedialog.asksaveasfilename(title="Save File As", defaultextension=".txt", filetypes=(("Text File","*.txt"),("CSV","*.csv")))
    with open(save_path, "w") as f:
        f.write(txt.get("1.0",tk.END))


open_btn = tk.Button(root, text="Open", command=open_file) 
open_btn.grid(row=10)
root.mainloop()