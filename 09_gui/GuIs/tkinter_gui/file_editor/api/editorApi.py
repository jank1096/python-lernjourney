from tkinter import filedialog, messagebox
import tkinter as tk

def new_file(text, statuslabel):
    text.delete("1.0",tk.END)
    statuslabel.config(text=f"Satus: [New]") 

def open_file(text, statuslabel):
    try:
        filename = filedialog.askopenfilename(defaultextension="*.txt", filetypes=(("Text","*.txt"),("All files","*.*")))
        with open(filename, "r+") as f:
            content = f.read()
            text.delete("1.0",tk.END)
            text.insert("1.0", content)
        statuslabel.config(text=f"Satus: [Open] {filename}")    
    
    except FileNotFoundError as e:
        statuslabel.config(text=f"Satus: [Error] {e}")

def save_file():
    pass

def close_app(root):
    root.destroy()

def show_about():
    pass