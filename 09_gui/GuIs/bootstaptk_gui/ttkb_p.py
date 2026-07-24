
import ttkbootstrap as ttkb



root = ttkb.Window(title="TTK Bootstrap") #, themename="flatly"
#root.title("TTK Bootstrap")
root.geometry("600x400")

#button = ttkb.Button(root, text="Click Me!", width=20) #, style="secondary.TButton"
#button.grid(row=0)
board = []
def play_and_switch(btn):
    print(btn)

for i in range(0,9):
    button = ttkb.Button(root, text=f"{i} Click Me!", width=10) #, style="secondary.TButton"
    if i <3:
        button.grid(row=0, column=i, sticky="ew", padx=2, pady=5)
    elif i > 2 and i<6:
        button.grid(row=1, column=i-3, sticky="ew", padx=2, pady=5)
    elif i > 5 and i<9:
        button.grid(row=2, column=i-6, sticky="ew", padx=2, pady=5) 
    
    button.config(command=lambda btn=button : play_and_switch(btn))
    board.append(button)

menu_bar = ttkb.Menu(root)

filemenu = ttkb.Menu(menu_bar, tearoff=0)
filemenu.add_command(label="Exit",command=root.quit)

menu_bar.add_cascade(label="File", menu=filemenu)

root.config(menu=menu_bar)

root.mainloop()