#import os

# os.environ['UBUNTU_MENUPROXY'] = '0'
# os.environ['GDK_BACKEND'] = 'x11' 
#os.environ['LIBGL_ALWAYS_SOFTWARE'] = '1'

import tkinter as tk
root = tk.Tk()


menu_bar = tk.Menu(root)

filemenu = tk.Menu(menu_bar, tearoff=0)

filemenu.add_command(label="New")
filemenu.add_command(label="Open")
filemenu.add_separator()
filemenu.add_command(label="Exit", command=root.quit)

menu_bar.add_cascade(label="File", menu= filemenu)
root.config(menu=menu_bar)

root.mainloop()