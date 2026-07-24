import tkinter as tk


root = tk.Tk()

root.title("OmniBuzz")

root.geometry("600x400")

#counter = 0
def printHello():
 #   global counter
  #  counter +=1
   # print("Hello from Button", counter)
   name = entry_name.get()
   password = entry_password.get()
   print(name, password, "yes" if var_yes_ckbx.get() else "no", var_no_ckbx.get(), var_sex.get())

# Label
tk.Label(root, text="Login").grid(column=1,row=1, columnspan=2)
tk.Label(root, text="Name:").grid(column=1,row=2)
tk.Label(root,text="Password:").grid(column=1,row=3)

# Button
tk.Button(root,text="Login", command=printHello).grid(column=2, row=4)

# Entry (Textbox)

entry_name = tk.Entry(root)
entry_name.grid(column=2,row=2)

entry_password = tk.Entry(root)
entry_password.grid(column=2,row=3)

# Checkbox

var_yes_ckbx = tk.IntVar()
tk.Checkbutton(root, text="Yes", variable=var_yes_ckbx).grid(column=1, row=5)

var_no_ckbx = tk.IntVar()
tk.Checkbutton(root, text="No", variable=var_no_ckbx).grid(column=1, row=6)

# Radio Button
var_sex = tk.StringVar()
tk.Radiobutton(root, text="Male", variable= var_sex, value="Male").grid(column=1, row= 7)
tk.Radiobutton(root, text="Female", variable= var_sex, value="Female").grid(column=1, row= 8)

lb = tk.Listbox(root)
lb.grid(column=4, row=2, rowspan=6)
lb.insert(0,"Apfel")
lb.insert(1,"Banana")
lb.insert(2,"Milch")
lb.insert(tk.END, "Tomaten")
lb.insert(tk.END, "Brot")

lb.delete(1) # Delete bestimmte element
lb.delete(tk.END) # Delete Letzte Element
lb.delete(0,tk.END) # Delete alle elemente (0, tk.END)
root.mainloop()