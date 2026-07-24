import tkinter as tk
import mqtt_service as mqs

customfont = ("Arial",16)
root = tk.Tk()

def send_msg(event):
    mqs.on_send(mqtt_client, username_entry.get(),msg_entry.get())
    msg_entry.delete(0,tk.END)


tk.Label(root,text="Username: ",font=customfont).grid(row=0,column=0, columnspan=2,padx=5,pady=10 )
username_entry = tk.Entry(root, font=customfont)
username_entry.grid(row=0, column=2, columnspan=2,padx=5,pady=10)

text_msgs = tk.Text(root, height=24, width=120)
text_msgs.grid(row=1, column=0, columnspan=12,padx=5,pady=10)


tk.Label(root,text="Message: ",font=customfont).grid(row=2,column=0, columnspan=2,padx=5,pady=10 )
msg_entry = tk.Entry(root, font=customfont)
msg_entry.grid(row=2, column=2, columnspan=2,padx=5,pady=10)

send_btn = tk.Button(root, text="Send", command= lambda : send_msg(event=None))
send_btn.grid(row=2, column=4, columnspan=2,padx=5,pady=10)
msg_entry.bind("<Return>", send_msg)

mqtt_client = mqs.connect(text_msgs,tk.END)

root.geometry("900x550")
root.title("ChatApp")




root.mainloop()