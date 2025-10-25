from tkinter import *
import random
from PIL import Image, ImageTk
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, filedialog, ttk
import sqlite3
import os
import subprocess
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, TableStyle, LongTable, Paragraph
from reportlab.lib.styles import ParagraphStyle
import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from projet_AGRI import  page_inventaire

def main():
    root = ctk.CTk()
    root.title("Application de Gestion de FNG Ferme")
    root.geometry("2000x700+0+0")
    root.configure(background='gray20')

    def app(root):
        la = tk.LabelFrame(root, bg='red')
        app = page_inventaire()
        la.pack(pady=20, fill='both')

    lab1 = ctk.CTkScrollableFrame(root,border_width=0,width=1300 ,height=700)

    frame1 = ctk.CTkLabel(lab1,bg_color= "gray20", width=1000, height=700)
    frame1.pack(fill="both",expand=True)

    produit=tk.Button(frame1,text="produits",command=app)
    produit.place(x=0,y=0,width=300,height=20)

    lab1.pack(fill="both",expand=True,padx=10,pady=10)

    #app = page_inventaire()


    root.mainloop()


if __name__=="__main__":
    main()