import  tkinter as ctk
import customtkinter as ctk
import threading
import time


root = ctk.CTk()
root.geometry("1200x700")
root.configure(fg_color="gray12")

lista = ["nom de famille:","prenom:","nom du pere:","nom de la mere",'famille']

labels = []
entry = []

frame = ctk.CTkFrame(root,fg_color='white')
#frame.pack(fill='y',expand=True,ipady=0)
frame.place(x=0, y=0)

for i,labels_text in enumerate(lista):
    lab = ctk.CTkLabel(frame, text=labels_text, font=("Times new roman", 20, "bold"),anchor='w',fg_color='#fff')
    lab.pack(pady=(10,0),padx=110,fill='y')

    labels.append(lab)

    ent = ctk.CTkEntry(frame)
    ent.pack(pady=10,padx=10,fill='y',ipady=0,ipadx=60)


root.mainloop()