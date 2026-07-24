import customtkinter as ctk

root = ctk.CTk()
root.geometry("600x400")
root.title("Hello CTK")

root._set_appearance_mode("Dark")

ctk.CTkButton(root, text="Click Me!", corner_radius=30, bg_color="gray").place(x=50, y=50)

root.mainloop()