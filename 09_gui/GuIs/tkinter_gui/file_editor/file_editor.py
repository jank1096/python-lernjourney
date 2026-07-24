import tkinter as tk
from api import new_file, open_file, save_file, close_app, show_about

root = tk.Tk()
root.geometry("600x400")
root.title("Editor")

root.rowconfigure(0,weight=1)
root.columnconfigure(0,weight=1)

menu_bar = tk.Menu(root)

filemenu = tk.Menu(menu_bar, tearoff=0)
filemenu.add_command(label="New", command=lambda: new_file(txt,statuslbl))
filemenu.add_separator()
filemenu.add_command(label="Open", command=lambda : open_file(txt,statuslbl))
filemenu.add_command(label="Save", command=save_file)
filemenu.add_separator()
filemenu.add_command(label="Exit", command=lambda : close_app(root))

aboutmenu = tk.Menu(menu_bar, tearoff=0)
aboutmenu.add_command(label="About", command=show_about)

menu_bar.add_cascade(label="File", menu=filemenu)
menu_bar.add_cascade(label="Help", menu=aboutmenu)

root.config(menu=menu_bar)

txt = tk.Text(root)
txt.grid(row=0,column=0, sticky="nsew")


statuslbl = tk.Label(root,text="Status:", anchor='w')
statuslbl.grid(row=1 ,sticky="ew")


root.mainloop()