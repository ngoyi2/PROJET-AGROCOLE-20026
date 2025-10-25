from tkinter import *
from tkinter import Tk, ttk
import tkinter as tk
import random
from PIL import Image, ImageTk
import customtkinter as ctk
import sqlite3
import os
from tkinter import ttk, messagebox
from tkinter import messagebox
from datetime import datetime

#from animationgif import my_label

ctk.set_appearance_mode("Dark")

champs = tk.Tk()
champs.geometry("2000x900")
champs.title("FNG FERME AGRICOL")
Image_Tk = tk.PhotoImage(file="MY_IMAGES\\fleur kabakudi.png")
champs.iconphoto(True, Image_Tk)
champs.config(bg='gray40')

imge1 = tk.PhotoImage(file="MY_IMAGES\\fleur1.png")
btimage = tk.PhotoImage(file="MY_IMAGES\\mangue.png",width=70,height=90)
colection = tk.PhotoImage(file="MY_IMAGES/colection fruits.png")
colection1 = tk.PhotoImage(file="MY_IMAGES/colection3.png")
colection2 = tk.PhotoImage(file="MY_IMAGES/colection5.png")

label_1 = Label(champs, bg="cyan", image=imge1, bd=340)

compteur = 0

# lllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllll

def database():
    conn = sqlite3.connect("my_ferme.db")
    cursor = conn.cursor()
    
    cursor.execute(""" CREATE TABLE IF NOT EXISTS Produits(nom_produit text, id_produit text, fournisseur text)""")
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Recoltes_Ventes (
            id_recolte INTEGER PRIMARY KEY AUTOINCREMENT,
            nom_produit TEXT,
            quantite REAL,
            prix_unitaire REAL,
            montant_total REAL,
            date_recolte TEXT,
            CONSTRAINT fk_produit
                FOREIGN KEY (nom_produit)
                REFERENCES Produits(nom_produit)
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Acheteurs (
            id_acheteur INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT,
            prenom TEXT,
            contact TEXT,
            adresse TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Travailleurs (
            id_travailleur INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT,
            prenom TEXT,
            poste TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Terrains (
            id_terrain INTEGER PRIMARY KEY AUTOINCREMENT,
            nom_terrain TEXT,
            superficie REAL,
            unite_superficie TEXT,
            localisation TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Intrants (
            id_intrant INTEGER PRIMARY KEY AUTOINCREMENT, 
            nom_intrant TEXT, 
            quantite REAL, 
            unite TEXT, 
            date_achat TEXT, 
            fournisseur TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS UtilisationIntrants (
            id_utilisation INTEGER PRIMARY KEY AUTOINCREMENT, 
            id_intrant INTEGER, 
            id_terrain INTEGER, 
            quantite_utilisee REAL, 
            date_utilisation TEXT, 
            FOREIGN KEY(id_intrant) REFERENCES Intrants(id_intrant), 
            FOREIGN KEY(id_terrain) REFERENCES Terrains(id_terrain)
        )
    """)
    
    # Nouvelle table pour les ventes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Ventes (
            id_vente INTEGER PRIMARY KEY AUTOINCREMENT,
            produit TEXT,
            acheteur TEXT,
            quantite REAL,
            prix_total REAL,
            
            date_vente TEXT,
            FOREIGN KEY (produit) REFERENCES Produits(nom_produit),
            FOREIGN KEY (acheteur) REFERENCES Acheteurs(nom)
        )
    """)

    # NOUVELLE TABLE POUR LE STOCK
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Stock (
            nom_produit TEXT PRIMARY KEY,
            quantite REAL,
            FOREIGN KEY (nom_produit) REFERENCES Produits(nom_produit)
        )
    """)

    conn.commit()
    conn.close()

def add_data(nom_produit, id_produit, fournisseur):
    conn = sqlite3.connect("my_ferme.db")
    cursor = conn.cursor()
    cursor.execute(""" INSERT INTO Produits VALUES (?, ?, ?)""", (nom_produit, id_produit, fournisseur))
    conn.commit()
    conn.close()
#&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&& debut page animmee$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
def annimmee_page():
    fenetre= tk.Frame(champs)

    # Chargez le GIF
    # Remplacez 'votre_gif.gif' par le chemin de votre fichier GIF
    gif_path = 'GIF_IMAGES/notification.gif'
    gif = Image.open(gif_path)

    # Créez un label pour afficher le GIF
    label_gif = tk.Label(fenetre)
    label_gif.place(x=0, y=20,width=300,height=400)

    # Liste pour stocker toutes les frames du GIF
    frames = []
    try:
        while True:
            frames.append(ImageTk.PhotoImage(gif.copy()))
            gif.seek(len(frames))  # Passer à la prochaine frame
    except EOFError:
        pass  # Fin de l'animation

    # Fonction pour animer le GIF
    def animate_gif(frame_index=0):
        """
        Met à jour l'image du label avec la prochaine frame du GIF.
        """
        # Configure l'image du label avec la frame actuelle
        label_gif.config(image=frames[frame_index])

        # Calcule l'index de la prochaine frame
        prochain_frame_index = (frame_index + 1) % len(frames)

        # Planifie la prochaine mise à jour (durée en millisecondes)
        # 50 millisecondes = 20 images par seconde
        fenetre.after(50, animate_gif, prochain_frame_index)

    # Démarrez l'animation
    #animate_gif()


    fenetre.place(x=50,y=50,width=500,height=500)
#ggggggggggggggggggggggggggggggggggggggggggggiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffff

# le gif qui boullie sur le feux le label qui contien l'image est page travalleurs
#Remplacez "votre_gif_anime.gif" par le chemin de votre fichier GIF
gif_path = "GIF_IMAGES/disabaa.gif"
class SmallGifLabel(tk.Label):
    def __init__(self, master, gif_path, size, text=""):
        tk.Label.__init__(self, master, text=text, compound="center",bg='gray12')

        # Charger le GIF et le décomposer en frames
        self.gif = Image.open(gif_path)
        self.frames = []
        try:
            while True:
                # Copier et redimensionner chaque frame
                frame = self.gif.copy()
                frame.thumbnail(size, Image.LANCZOS) # Redimensionne la frame à la taille désirée
                self.frames.append(frame)
                self.gif.seek(len(self.frames))
        except EOFError:
            pass  # Fin de la séquence du GIF
        self.tk_frames = [ImageTk.PhotoImage(frame) for frame in self.frames]
        self.current_frame = 0
        self.delay = self.gif.info.get("duration", 100) # Durée de chaque frame (100ms par défaut)
        self.animate()
    def animate(self):
        """Met à jour l'image affichée pour créer l'animation."""
        self.config(image=self.tk_frames[self.current_frame])
        self.current_frame = (self.current_frame + 1) % len(self.tk_frames)
        self.after(self.delay, self.animate)
# --- Créer l'interface ---
#root = tk.Tk()
#root.title("Label avec petit GIF")

# Définir la nouvelle taille pour le GIF
petite_taille = (370, 370)

# Créer une instance de notre label personnalisé avec la nouvelle taille
#my_label = SmallGifLabel(root, gif_path, petite_taille, text="Ceci est un petit GIF animé !")
#my_label.pack(pady=10, padx=10)


# ==============================DEBUT PAGE PRODUITS ===========================================
def page_produits():
    def forwaard_to_champs():
        produit.destroy()
        champs.update()

    couleur_par_defaut = ctk.ThemeManager.theme["CTkEntry"]["border_color"]
    couleur_avertissement = "red"

    def remove_highlight_warning(entry):
        if entry.cget("border_color") == couleur_avertissement and entry.get() != "":
            entry.configure(border_color=couleur_par_defaut)

    def simuler_avertissement():
        if nom_produit_ent.get() == "":
            nom_produit_ent.configure(border_color=couleur_avertissement)

    def check_if_id_allready_exist(id_produit_a_verifier):
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM Produits WHERE id_produit = ?", (id_produit_a_verifier,))
        response = cursor.fetchone()
        conn.close()
        return response is not None

    def check_if_name_allready_exist(nom_produit_a_verifier):
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM Produits WHERE nom_produit = ?", (nom_produit_a_verifier,))
        response = cursor.fetchone()
        conn.close()
        return response is not None

    def check_inpoot_validation():
        nom_p = nom_produit_ent.get()
        id_p = id_de_produit_ent.get()
        fournisseur_p = fournisseur_produit_ent.get()

        if nom_p == "Choisissez une culture" or nom_p == "":
            nom_produit_ent.configure(border_color='red')
            nom_produit_ent.focus()
            messagebox.showerror("Erreur", "Veuillez choisir un Nom de Produit.")
        elif id_p == "":
            id_de_produit_ent.configure(border_color='red')
            id_de_produit_ent.focus()
            messagebox.showerror("Erreur", "Veuillez remplir l'Id.")
        elif fournisseur_p == "":
            fournisseur_produit_ent.configure(border_color='red')
            fournisseur_produit_ent.focus()
            messagebox.showerror("Erreur", "Veuillez remplir le nom de fournisseur.")
        elif check_if_id_allready_exist(id_produit_a_verifier=id_p):
            id_de_produit_ent.configure(border_color='red')
            id_de_produit_ent.focus()
            messagebox.showerror("Erreur", f"Le produit avec l'ID {id_p} existe déjà. Veuillez utiliser un autre ID.")
        elif check_if_name_allready_exist(nom_produit_a_verifier=nom_p):
            nom_produit_ent.configure(border_color='red')
            nom_produit_ent.focus()
            messagebox.showerror("Erreur", f"Le produit '{nom_p}' est déjà enregistré. ")
        else:
            add_data(nom_produit=nom_p,
                     id_produit=id_p,
                     fournisseur=fournisseur_p)
            messagebox.showinfo(message='Félicitation, un produit a été enregistré avec succès !')
            nom_produit_ent.set('Choisissez une culture')
            id_de_produit_ent.configure(state=ctk.NORMAL)
            id_de_produit_ent.delete(0, ctk.END)
            fournisseur_produit_ent.delete(0, ctk.END)
            generate_id_number()

    def coulleur1(event):
        live.config(bg="red")

    def couleur2(event):
        live.config(bg='gray12')

    produit = tk.Frame(champs, bg='gray12', bd=7)

    scrollbar = tk.Scrollbar(produit)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    titre = Label(produit, text="PAGE D'ENREGISTREMENT DES PRODUITS AGRICOLES FNG FERME", font=("TIMES NEW ROMAN", 20),
                  bg='gray12', fg='cyan')
    titre.place(x=140, y=0, width=900, height=30)
    live = tk.Button(produit, text='X', bd=0, bg='gray12', fg='white', font=("Arial", 13), command=forwaard_to_champs)
    live.place(x=1319, y=0, width=40)
    live.bind("<Enter>", coulleur1)
    live.bind("<Leave>", couleur2)

    options = ["Haricot", "Pommes de terre", "Maïs", "Tomate", "Soja", "Riz", "Amarente", "Oseil", "Gourge", "Gombo",
               "Choux", 'Obrgeine', 'Amorel', 'Matembele', 'Epinard']

    nom_produit = Label(produit, text="Nom de Produit", font=("Arial", 20), bg='gray12', fg='#fff')
    nom_produit.place(x=50, y=90)
    nom_produit_ent = ctk.CTkComboBox(master=produit,
                                      values=options,
                                      width=290,
                                      state=NORMAL,
                                      height=40,
                                      font=("Arial", 20),
                                      corner_radius=20, border_color='yellow',
                                      border_width=2)
    nom_produit_ent.place(x=50, y=150)
    nom_produit_ent.bind("<Key>", lambda event: remove_highlight_warning(nom_produit_ent))

    id_de_produit = Label(produit, text="ID de Produit", font=("Arial", 20), bg='gray12', fg='#fff')
    id_de_produit.place(x=50, y=290)
    id_de_produit_ent = ctk.CTkEntry(produit, font=("Arial", 20), corner_radius=20, width=290, height=40)
    id_de_produit_ent.place(x=50, y=350)

    def generate_id_number():
        generated_id = ''
        for _ in range(4):
            generated_id += str(random.randint(0, 9))

        if not check_if_id_allready_exist(id_produit_a_verifier=generated_id):
            id_de_produit_ent.configure(state=ctk.NORMAL)
            id_de_produit_ent.delete(0, ctk.END)
            id_de_produit_ent.insert(ctk.END, generated_id)
            id_de_produit_ent.configure(state=ctk.DISABLED)
        else:
            generate_id_number()

    fournisseur_produit = Label(produit, text="Nom de fournisseur", font=("Arial", 20), bg='gray12', fg='#fff')
    fournisseur_produit.place(x=420, y=290)
    fournisseur_produit_ent = ctk.CTkEntry(produit, font=("Arial", 20), corner_radius=20, width=290, height=40,
                                           placeholder_text="entrer le nom de fournisseur", border_color='yellow',
                                           border_width=2)
    fournisseur_produit_ent.place(x=390, y=350)
    fournisseur_produit_ent.bind("<Key>", lambda event: remove_highlight_warning(fournisseur_produit_ent))

    register_btn = ctk.CTkButton(produit, font=("Arial", 20), corner_radius=20, width=290, height=40,
                                 text="Enregistrer le nom de produits ", command=check_inpoot_validation)
    register_btn.place(x=50, y=450)

    voir_produits_btn = ctk.CTkButton(produit, font=("Arial", 20), corner_radius=20, width=290, height=40,
                                      text=" liste de produits", command=liste_produits)
    voir_produits_btn.place(x=390, y=150)

    generate_id_number()
    frame = tk.Frame(produit, width=340, height=300, bg="gray12")
    frame.place(x=700, y=25, width=700, height=700)
    frame.pack_propagate()

    chemin_photos = ["MY_IMAGES/fleur kabakudi.png", "MY_IMAGES/fleur1.png", "MY_IMAGES/Screenshot_20250625-173837.jpg",
                     "MY_IMAGES/Screenshot_20250823-163958.jpg", "MY_IMAGES/Screenshot_20250829-210511.jpg",
                     "MY_IMAGES/Screenshot_20250907-172704.jpg", "MY_IMAGES/Screenshot_20250904-215017.jpg",'MY_IMAGES/ditala.jpg','MY_IMAGES/fruits.jpg','MY_IMAGES/mayang.jpg']
    photos = []
    for chemin in chemin_photos:
        image = Image.open(chemin)
        image = image.resize((600, 600))
        photos.append(ImageTk.PhotoImage(image))

    label_photo = tk.Label(frame)
    label_photo.pack(expand=True)

    def changer_photo():
        global compteur
        label_photo.config(image=photos[compteur])
        compteur = (compteur + 1) % len(photos)
        produit.after(5000, changer_photo)

    changer_photo()
    #annimmee_page()
    produit.place(x=0, y=0, width=2000, height=900)

# ==============================FIN PAGE PRODUITS =========================================

# ==============================DEBUT LISTE PRODUITS =======================================
def liste_produits():
    def fetch_product_data(query="SELECT * FROM Produits"):
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute(query)
        data = cursor.fetchall()
        conn.close()
        return data

    def display_products(query="SELECT * FROM Produits"):
        for item in product_tree.get_children():
            product_tree.delete(item)

        products = fetch_product_data(query)

        for product in products:
            product_tree.insert("", tk.END, values=product)

    def search_products():
        search_term = find_by_entry.get().strip()
        search_option = find_by_option_ent.get().strip()

        if not search_term:
            messagebox.showwarning("Avertissement", "Veuillez entrer un terme de recherche.")
            display_products()
            return

        if search_option == "ID":
            query = f"SELECT * FROM Produits WHERE id_produit LIKE '%{search_term}%'"
        elif search_option == "Name":
            query = f"SELECT * FROM Produits WHERE nom_produit LIKE '%{search_term}%'"
        elif search_option == "Id Fournisseur":
            query = f"SELECT * FROM Produits WHERE fournisseur LIKE '%{search_term}%'"
        else:
            messagebox.showerror("Erreur", "Option de recherche invalide.")
            return

        display_products(query)

    def delete_product():
        selected_item = product_tree.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner un produit à supprimer.")
            return

        product_id = product_tree.item(selected_item)['values'][1]

        confirmation = messagebox.askyesno("Confirmer la suppression",
                                           f"Êtes-vous sûr de vouloir supprimer le produit avec l'ID {product_id} ?")
        if confirmation:
            conn = sqlite3.connect("my_ferme.db")
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Produits WHERE id_produit = ?", (product_id,))
            conn.commit()
            conn.close()
            display_products()
            messagebox.showinfo("Succès", "Produit supprimé avec succès.")

    def forwaard_to_champs():
        liste_prod.destroy()
        champs.update()

    liste_prod = tk.Frame(champs, bg='red')

    list_frame = ttk.LabelFrame(liste_prod, text="Liste des Produits")
    list_frame.place(x=0, y=0, width=1200, height=900)
    product_tree = ttk.Treeview(list_frame, columns=("Nom_de_produit", "id_produit", "fournisseur"),
                                show="headings")
    product_tree.heading("Nom_de_produit", text="Nom Produit")
    product_tree.heading("id_produit", text="ID Produit")
    product_tree.heading("fournisseur", text="Fournisseur")

    product_tree.column("Nom_de_produit", width=150)
    product_tree.column("id_produit", width=150)
    product_tree.column("fournisseur", width=120)
    product_tree.pack(fill="both", expand=True)

    action_frame = ttk.Frame(liste_prod)
    action_frame.place(x=1200, y=0, width=200, height=900)

    find_by_entry = ctk.CTkEntry(action_frame, font=("Arial", 16), width=160, height=30,
                                 placeholder_text="Rechercher...")
    find_by_entry.place(x=0, y=40)

    search_button = ctk.CTkButton(action_frame, text="Rechercher", command=search_products, width=150, height=30)
    search_button.place(x=0, y=90)

    options = ['ID', 'Name', 'Id Fournisseur']
    find_by_option_ent = ctk.CTkComboBox(master=action_frame, values=options, width=160, state=NORMAL, height=40,
                                         font=("Arial", 16), corner_radius=20, border_color='yellow', border_width=2)
    find_by_option_ent.set("Name")
    find_by_option_ent.place(x=0, y=140)

    delete_button = ctk.CTkButton(action_frame, text="Supprimer Produit", command=delete_product, width=150, height=30)
    delete_button.place(x=0, y=200)

    refresh_button = ctk.CTkButton(action_frame, text="Actualiser Liste", command=lambda: display_products(), width=150,
                                   height=30)
    refresh_button.place(x=0, y=250)

    def coulleur1(event):
        live.config(bg="red")

    def couleur2(event):
        live.config(bg='gray12')

    live = tk.Button(action_frame, text='X', bd=0, bg='gray53', fg='white', font=("Arial", 13),
                     command=forwaard_to_champs)
    live.place(x=119, y=0, width=40)
    live.bind("<Enter>", coulleur1)
    live.bind("<Leave>", couleur2)

    display_products()
    liste_prod.place(x=0, y=0, width=2000, height=900)

# ==============================FIN LISTE PRODUITS =======================================

# ----------------- NOUVELLES PAGES -----------------
def page_recolte_vente():
    def forwaard_to_champs():
        page.destroy()
        champs.update()

    def fetch_produits():
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT nom_produit FROM Produits")
        produits = [row[0] for row in cursor.fetchall()]
        conn.close()
        return produits

    def calculate_total_amount(event=None):
        try:
            quantite = float(quantite_ent.get())
            prix = float(prix_unitaire_ent.get())
            montant_total = quantite * prix
            montant_total_label.configure(text=f"Montant Total: {montant_total:.2f} $")
        except ValueError:
            montant_total_label.configure(text="Montant Total: 0.00 $")

    def add_recolte():
        nom_produit = produit_ent.get()
        quantite = quantite_ent.get()
        prix_unitaire = prix_unitaire_ent.get()
        
        if not nom_produit or not quantite or not prix_unitaire:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs.")
            return
        
        try:
            quantite = float(quantite)
            prix_unitaire = float(prix_unitaire)
            montant_total = quantite * prix_unitaire
        except ValueError:
            messagebox.showerror("Erreur", "La quantité et le prix unitaire doivent être des nombres.")
            return

        date = date_ent.get()
        
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Recoltes_Ventes (nom_produit, quantite, prix_unitaire, montant_total, date_recolte)
            VALUES (?, ?, ?, ?, ?)
        """, (nom_produit, quantite, prix_unitaire, montant_total, date))

        # MISE À JOUR DU STOCK
        cursor.execute("SELECT quantite FROM Stock WHERE nom_produit = ?", (nom_produit,))
        result = cursor.fetchone()
        if result:
            nouvelle_quantite = result[0] + quantite
            cursor.execute("UPDATE Stock SET quantite = ? WHERE nom_produit = ?", (nouvelle_quantite, nom_produit))
        else:
            cursor.execute("INSERT INTO Stock (nom_produit, quantite) VALUES (?, ?)", (nom_produit, quantite))
        
        conn.commit()
        conn.close()
        
        messagebox.showinfo("Succès", "Récolte enregistrée avec succès. Le stock a été mis à jour.")
        display_recoltes()

    def display_recoltes():
        for item in recolte_tree.get_children():
            recolte_tree.delete(item)
        
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Recoltes_Ventes ORDER BY date_recolte DESC")
        recoltes = cursor.fetchall()
        conn.close()
        
        for recolte in recoltes:
            recolte_tree.insert("", tk.END, values=recolte)


    page = tk.Frame(champs, bg='gray12', bd=7)

    titre = Label(page, text="PAGE DE RÉCOLTE ET VENTE DE PRODUITS", font=("TIMES NEW ROMAN", 20),
                  bg='gray12', fg='cyan')
    titre.pack(pady=10)

    iml = Label(page,bg='gray12',image=colection)
    iml.place(x= 9,y= 10, width=150, height=150)
#
    imla = Label(page, bg='gray12', image=colection1)
    imla.place(x=160, y=150, width=150, height=150)
#
    imlab = Label(page, bg='gray12', image=colection2)
    imlab.place(x=290, y=10, width= 150, height=150)

    live = tk.Button(page, text='X', bd=0, bg='gray12', fg='white', font=("Arial", 13), command=forwaard_to_champs)
    live.place(x=1319, y=0, width=40)
    live.bind("<Enter>", lambda e: live.config(bg="red"))
    live.bind("<Leave>", lambda e: live.config(bg="gray12"))

    form_frame = tk.Frame(page, bg='gray20', padx=20, pady=20)
    form_frame.pack(pady=20)
    #form_frame.place(x=0,y=1100, width=200, height=200)
    
    Label(form_frame, text="Produit:", font=("Arial", 16), bg='gray20', fg='white').grid(row=0, column=0, sticky='w')
    produit_ent = ctk.CTkComboBox(form_frame, values=fetch_produits(), width=250, font=("Arial", 16))
    produit_ent.grid(row=0, column=1, padx=10, pady=5)
    
    Label(form_frame, text="Quantité (kg/unité):", font=("Arial", 16), bg='gray20', fg='white').grid(row=1, column=0, sticky='w')
    quantite_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    quantite_ent.grid(row=1, column=1, padx=10, pady=5)
    quantite_ent.bind("<KeyRelease>", calculate_total_amount)
    
    Label(form_frame, text="Prix Unitaire ($):", font=("Arial", 16), bg='gray20', fg='white').grid(row=2, column=0, sticky='w')
    prix_unitaire_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    prix_unitaire_ent.grid(row=2, column=1, padx=10, pady=5)
    prix_unitaire_ent.bind("<KeyRelease>", calculate_total_amount)
    
    montant_total_label = Label(form_frame, text="Montant Total: 0.00 $", font=("Arial", 16), bg='gray20', fg='white')
    montant_total_label.grid(row=3, column=0, columnspan=2, pady=5)
    
    Label(form_frame, text="Date (AAAA-MM-JJ):", font=("Arial", 16), bg='gray20', fg='white').grid(row=4, column=0, sticky='w')
    date_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    date_ent.grid(row=4, column=1, padx=10, pady=5)
    
    add_btn = ctk.CTkButton(form_frame, text="Enregistrer Récolte", command=add_recolte)
    add_btn.grid(row=5, columnspan=2, pady=10)

    recolte_frame = tk.Frame(page, bg='gray20', padx=10, pady=10)
    #recolte_frame.pack(expand=True, fill='both', padx=20)
    recolte_frame.place(x=0,y=400, width=1350, height=300)
    
    recolte_tree = ttk.Treeview(recolte_frame, columns=("ID", "Produit", "Quantité", "Prix Unitaire", "Total", "Date"), show="headings")
    recolte_tree.heading("ID", text="ID")
    recolte_tree.heading("Produit", text="Produit")
    recolte_tree.heading("Quantité", text="Quantité (kg/unité)")
    recolte_tree.heading("Prix Unitaire", text="Prix Unitaire ($)")
    recolte_tree.heading("Total", text="Montant Total ($)")
    recolte_tree.heading("Date", text="Date de Récolte")
    recolte_tree.pack(expand=True, fill='both')

    scrollbar = ttk.Scrollbar(recolte_frame, orient="vertical", command=recolte_tree.yview)
    #scrollbar.pack(expand=True, fill='both', padx=20)
    scrollbar.place(x=1320,y=0,width=20,height=700)
    recolte_tree.configure(yscrollcommand=scrollbar.set)

    display_recoltes()

    page.place(x=0, y=0, width=1450, height=700)

def page_liste_travailleurs():

    def forwaard_to_champs():
        page.destroy()
        champs.update()

    def create_workers_table():
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Travailleurs (
                id_travailleur INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT,
                prenom TEXT,
                poste TEXT
            )
        """)
        conn.commit()
        conn.close()

    def add_worker():
        nom = nom_ent.get()
        prenom = prenom_ent.get()
        poste = poste_ent.get()

        if not nom or not prenom or not poste:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs.")
            return

        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Travailleurs (nom, prenom, poste) VALUES (?, ?, ?)", (nom, prenom, poste))
        conn.commit()
        conn.close()
        messagebox.showinfo("Succès", "Travailleur enregistré avec succès.")
        nom_ent.delete(0, 'end')
        prenom_ent.delete(0, 'end')
        poste_ent.delete(0, 'end')
        display_workers()

    def display_workers():
        for item in workers_tree.get_children():
            workers_tree.delete(item)

        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Travailleurs")
        workers = cursor.fetchall()
        conn.close()

        for worker in workers:
            workers_tree.insert("", tk.END, values=worker)
    
    create_workers_table()

    page = tk.Frame(champs, bg='gray12', bd=7)
    titre = Label(page, text="PAGE DE GESTION DES TRAVAILLEURS", font=("TIMES NEW ROMAN", 20),
                  bg='gray12', fg='cyan')
    titre.pack(pady=10)

    my_label = SmallGifLabel(page,gif_path, petite_taille, text="")
    my_label.place(x=90,y=-40,width=400,height=300)

    live = tk.Button(page, text='X', bd=0, bg='gray12', fg='white', font=("Arial", 13), command=forwaard_to_champs)
    live.place(x=1319, y=0, width=40)
    live.bind("<Enter>", lambda e: live.config(bg="red"))
    live.bind("<Leave>", lambda e: live.config(bg="gray12"))

    form_frame = tk.Frame(page, bg='gray20', padx=20, pady=20)
    form_frame.pack(pady=20)

    Label(form_frame, text="Nom:", font=("Arial", 16), bg='gray20', fg='white').grid(row=0, column=0, sticky='w')
    nom_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    nom_ent.grid(row=0, column=1, padx=10, pady=5)

    Label(form_frame, text="Prénom:", font=("Arial", 16), bg='gray20', fg='white').grid(row=1, column=0, sticky='w')
    prenom_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    prenom_ent.grid(row=1, column=1, padx=10, pady=5)
    
    Label(form_frame, text="Poste:", font=("Arial", 16), bg='gray20', fg='white').grid(row=2, column=0, sticky='w')
    poste_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    poste_ent.grid(row=2, column=1, padx=10, pady=5)

    add_btn = ctk.CTkButton(form_frame, text="Ajouter Travailleur", command=add_worker)
    add_btn.grid(row=3, columnspan=2, pady=10)

    workers_frame = tk.Frame(page, bg='gray20', padx=10, pady=10)
    workers_frame.pack(expand=True, fill='both', padx=20)
    
    workers_tree = ttk.Treeview(workers_frame, columns=("ID", "Nom", "Prénom", "Poste"), show="headings")
    workers_tree.heading("ID", text="ID")
    workers_tree.heading("Nom", text="Nom")
    workers_tree.heading("Prénom", text="Prénom")
    workers_tree.heading("Poste", text="Poste")
    workers_tree.pack(expand=True, fill='both')
    workers_frame.place(x=0,y=300,width=1350,height=700)


    scrollbar = ttk.Scrollbar(workers_tree, orient="vertical", command=workers_tree.yview)
    scrollbar.pack(side=tk.RIGHT, fill='y')
    workers_tree.configure(yscrollcommand=scrollbar.set)

    display_workers()
    
    page.place(x=0, y=0, width=2000, height=900)

def page_acheteurs_produits():
    def forwaard_to_champs():
        page.destroy()
        champs.update()
    
    def add_acheteur():
        nom = nom_ent.get()
        prenom = prenom_ent.get()
        contact = contact_ent.get()
        adresse = adresse_ent.get()
        
        if not nom or not prenom:
            messagebox.showerror("Erreur", "Le nom et le prénom de l'acheteur sont obligatoires.")
            return

        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Acheteurs (nom, prenom, contact, adresse)
            VALUES (?, ?, ?, ?)
        """, (nom, prenom, contact, adresse))
        conn.commit()
        conn.close()
        
        messagebox.showinfo("Succès", "Acheteur enregistré avec succès.")
        nom_ent.delete(0, 'end')
        prenom_ent.delete(0, 'end')
        contact_ent.delete(0, 'end')
        adresse_ent.delete(0, 'end')
        display_acheteurs()

    def display_acheteurs():
        for item in acheteurs_tree.get_children():
            acheteurs_tree.delete(item)
        
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Acheteurs ORDER BY nom ASC")
        acheteurs = cursor.fetchall()
        conn.close()
        
        for acheteur in acheteurs:
            acheteurs_tree.insert("", tk.END, values=acheteur)
            
    page = tk.Frame(champs, bg='gray12', bd=7)
    titre = Label(page, text="PAGE DE GESTION DES ACHETEURS DE PRODUITS", font=("TIMES NEW ROMAN", 20),
                  bg='gray12', fg='cyan')
    titre.pack(pady=10)

    live = tk.Button(page, text='X', bd=0, bg='gray12', fg='white', font=("Arial", 13), command=forwaard_to_champs)
    live.place(x=1319, y=0, width=40)
    live.bind("<Enter>", lambda e: live.config(bg="red"))
    live.bind("<Leave>", lambda e: live.config(bg="gray12"))

    form_frame = tk.Frame(page, bg='gray20', padx=20, pady=20)
    form_frame.pack(pady=20)
    
    Label(form_frame, text="Nom:", font=("Arial", 16), bg='gray20', fg='white').grid(row=0, column=0, sticky='w')
    nom_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    nom_ent.grid(row=0, column=1, padx=10, pady=5)
    
    Label(form_frame, text="Prénom:", font=("Arial", 16), bg='gray20', fg='white').grid(row=1, column=0, sticky='w')
    prenom_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    prenom_ent.grid(row=1, column=1, padx=10, pady=5)
    
    Label(form_frame, text="Contact:", font=("Arial", 16), bg='gray20', fg='white').grid(row=2, column=0, sticky='w')
    contact_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    contact_ent.grid(row=2, column=1, padx=10, pady=5)

    Label(form_frame, text="Adresse:", font=("Arial", 16), bg='gray20', fg='white').grid(row=3, column=0, sticky='w')
    adresse_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    adresse_ent.grid(row=3, column=1, padx=10, pady=5)
    
    add_btn = ctk.CTkButton(form_frame, text="Ajouter Acheteur", command=add_acheteur)
    add_btn.grid(row=4, columnspan=2, pady=10)

    acheteurs_frame = tk.Frame(page, bg='gray20', padx=10, pady=10)
    #acheteurs_frame.pack(expand=True, fill='both', padx=20)
    acheteurs_frame.place(x=0,y=400,width=1350,height=700)
    
    acheteurs_tree = ttk.Treeview(acheteurs_frame, columns=("ID", "Nom", "Prénom", "Contact", "Adresse"), show="headings")
    acheteurs_tree.heading("ID", text="ID")
    acheteurs_tree.heading("Nom", text="Nom")
    acheteurs_tree.heading("Prénom", text="Prénom")
    acheteurs_tree.heading("Contact", text="Contact")
    acheteurs_tree.heading("Adresse", text="Adresse")
    acheteurs_tree.pack(expand=True, fill='both')

    scrollbar = ttk.Scrollbar(acheteurs_tree, orient="vertical", command=acheteurs_tree.yview)
    scrollbar.pack(side=tk.RIGHT, fill='y')
    acheteurs_tree.configure(yscrollcommand=scrollbar.set)

    display_acheteurs()
    
    page.place(x=0, y=0, width=2000, height=900)

def page_terrains_enregistrements():
    def forwaard_to_champs():
        page.destroy()
        champs.update()



    def add_terrain():
        nom_terrain = nom_ent.get()
        superficie = superficie_ent.get()
        unite_superficie = unite_ent.get()
        localisation = localisation_ent.get()

        if not nom_terrain or not superficie or not unite_superficie or not localisation:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs.")
            return
        
        try:
            superficie = float(superficie)
        except ValueError:
            messagebox.showerror("Erreur", "La superficie doit être un nombre.")
            return

        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Terrains (nom_terrain, superficie, unite_superficie, localisation) VALUES (?, ?, ?, ?)", 
                       (nom_terrain, superficie, unite_superficie, localisation))
        conn.commit()
        conn.close()
        messagebox.showinfo("Succès", "Terrain enregistré avec succès.")
        nom_ent.delete(0, 'end')
        superficie_ent.delete(0, 'end')
        unite_ent.set("Hectare (ha)")
        localisation_ent.delete(0, 'end')
        display_terrains()

    def display_terrains():
        for item in terrains_tree.get_children():
            terrains_tree.delete(item)
        
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Terrains")
        terrains = cursor.fetchall()
        conn.close()
        
        for terrain in terrains:
            terrains_tree.insert("", tk.END, values=terrain)

    def delete_terrain():
        selected_item = terrains_tree.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner un terrain à supprimer.")
            return

        terrain_id = terrains_tree.item(selected_item)['values'][0]

        confirmation = messagebox.askyesno("Confirmer la suppression",
                                           f"Êtes-vous sûr de vouloir supprimer ce terrain (ID: {terrain_id}) ?")
        if confirmation:
            conn = sqlite3.connect("my_ferme.db")
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Terrains WHERE id_terrain = ?", (terrain_id,))
            conn.commit()
            conn.close()
            display_terrains()
            messagebox.showinfo("Succès", "Terrain supprimé avec succès.")

    create_terrains_table()

    page = tk.Frame(champs, bg='gray12', bd=7)
    titre = Label(page, text="PAGE D'ENREGISTREMENT ET DE GESTION DES TERRAINS", font=("TIMES NEW ROMAN", 18),
                  bg='gray12', fg='cyan')
    titre.place(x=290,y=0,height=40,width=700)


    live = tk.Button(page, text='X', bd=0, bg='gray12', fg='white', font=("Arial", 13), command=forwaard_to_champs)
    live.place(x=1319, y=0, width=40)
    live.bind("<Enter>", lambda e: live.config(bg="red"))
    live.bind("<Leave>", lambda e: live.config(bg="gray12"))

    form_frame = tk.Frame(page, bg='gray20', padx=20, pady=20)
    form_frame.place(x=500,y=90,height=400,width=600)
    
    Label(form_frame, text="Nom du terrain:", font=("Arial", 16), bg='gray20', fg='white').grid(row=0, column=0, sticky='w')
    nom_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    nom_ent.grid(row=0, column=1, padx=10, pady=5)
    
    Label(form_frame, text="Superficie:", font=("Arial", 16), bg='gray20', fg='white').grid(row=1, column=0, sticky='w')
    superficie_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    superficie_ent.grid(row=1, column=1, padx=10, pady=5)

    Label(form_frame, text="Unité de mesure:", font=("Arial", 16), bg='gray20', fg='white').grid(row=2, column=0, sticky='w')
    unite_options = ["Hectare (ha)", "Acre (ac)", "Mètre carré (m²)"]
    unite_ent = ctk.CTkComboBox(form_frame, values=unite_options, width=250, font=("Arial", 16))
    unite_ent.set("Hectare (ha)")
    unite_ent.grid(row=2, column=1, padx=10, pady=5)

    Label(form_frame, text="Localisation:", font=("Arial", 16), bg='gray20', fg='white').grid(row=3, column=0, sticky='w')
    localisation_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    localisation_ent.grid(row=3, column=1, padx=10, pady=5)
    
    add_btn = ctk.CTkButton(form_frame, text="Ajouter Terrain", command=add_terrain)
    add_btn.grid(row=4, columnspan=2, pady=10)

    terrains_frame = tk.Frame(page, bg='gray20', padx=10, pady=10)
    terrains_frame.place(x=0,y=500,width=1350,height=700)
    
    terrains_tree = ttk.Treeview(terrains_frame, columns=("ID", "Nom", "Superficie", "Unité", "Localisation"), show="headings")
    terrains_tree.heading("ID", text="ID")
    terrains_tree.heading("Nom", text="Nom du Terrain")
    terrains_tree.heading("Superficie", text="Superficie")
    terrains_tree.heading("Unité", text="Unité")
    terrains_tree.heading("Localisation", text="Localisation")
    terrains_tree.pack(side=tk.LEFT, expand=True, fill='both')

    
    scrollbar = ttk.Scrollbar(terrains_frame, orient="vertical", command=terrains_tree.yview)
    scrollbar.pack(side=tk.RIGHT, fill='y')
    terrains_tree.configure(yscrollcommand=scrollbar.set)

    action_frame = tk.Frame(page, bg='gray12')
    action_frame.pack(pady=10)
    
    refresh_btn = ctk.CTkButton(form_frame, text="Actualiser", command=display_terrains,height=40,width=210)
    refresh_btn.place(x=0,y=300)

    
    delete_btn = ctk.CTkButton(form_frame, text="Supprimer le terrain sélectionné", command=delete_terrain,height=40,width=210)
    delete_btn.place(x=300, y=300)

    display_terrains()
    
    page.place(x=0, y=0, width=2000, height=900)
    
def page_logistique():
    def forwaard_to_champs():
        page.destroy()
        champs.update()

    def add_intrant():
        nom = nom_intrant_ent.get()
        quantite = quantite_intrant_ent.get()
        unite = unite_intrant_ent.get()
        date = date_achat_ent.get()
        fournisseur = fournisseur_ent.get()

        if not all([nom, quantite, unite, date, fournisseur]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs.")
            return

        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Intrants (nom_intrant, quantite, unite, date_achat, fournisseur) VALUES (?, ?, ?, ?, ?)", (nom, quantite, unite, date, fournisseur))
        conn.commit()
        conn.close()
        messagebox.showinfo("Succès", "Intrant ajouté avec succès.")
        display_intrants()
        nom_intrant_ent.delete(0, 'end')
        quantite_intrant_ent.delete(0, 'end')
        unite_intrant_ent.delete(0, 'end')
        date_achat_ent.delete(0, 'end')
        fournisseur_ent.delete(0, 'end')

    def display_intrants():
        for item in intrants_tree.get_children():
            intrants_tree.delete(item)
        
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Intrants")
        intrants = cursor.fetchall()
        conn.close()
        
        for intrant in intrants:
            intrants_tree.insert("", tk.END, values=intrant)

    page = tk.Frame(champs, bg='gray12', bd=7)
    titre = Label(page, text="PAGE DE GESTION LOGISTIQUE (INTRANTS)", font=("TIMES NEW ROMAN", 20), bg='gray12', fg='cyan')
    titre.pack(pady=10)

    live = tk.Button(page, text='X', bd=0, bg='gray12', fg='white', font=("Arial", 13), command=forwaard_to_champs)
    live.place(x=1319, y=0, width=40)
    live.bind("<Enter>", lambda e: live.config(bg="red"))
    live.bind("<Leave>", lambda e: live.config(bg="gray12"))

    add_frame = tk.LabelFrame(page, text="Ajouter un Intrant", bg='gray20', fg='white', padx=10, pady=10)
    add_frame.pack(pady=10)

    Label(add_frame, text="Nom Intrant:", font=("Arial", 12), bg='gray20', fg='white').grid(row=0, column=0, sticky='w', padx=5, pady=2)
    nom_intrant_ent = ctk.CTkEntry(add_frame, width=200, font=("Arial", 12))
    nom_intrant_ent.grid(row=0, column=1, padx=5, pady=2)
    
    Label(add_frame, text="Quantité:", font=("Arial", 12), bg='gray20', fg='white').grid(row=1, column=0, sticky='w', padx=5, pady=2)
    quantite_intrant_ent = ctk.CTkEntry(add_frame, width=200, font=("Arial", 12))
    quantite_intrant_ent.grid(row=1, column=1, padx=5, pady=2)
    
    Label(add_frame, text="Unité:", font=("Arial", 12), bg='gray20', fg='white').grid(row=2, column=0, sticky='w', padx=5, pady=2)
    unite_intrant_ent = ctk.CTkEntry(add_frame, width=200, font=("Arial", 12))
    unite_intrant_ent.grid(row=2, column=1, padx=5, pady=2)
    
    Label(add_frame, text="Date Achat (YYYY-MM-DD):", font=("Arial", 12), bg='gray20', fg='white').grid(row=3, column=0, sticky='w', padx=5, pady=2)
    date_achat_ent = ctk.CTkEntry(add_frame, width=200, font=("Arial", 12))
    date_achat_ent.grid(row=3, column=1, padx=5, pady=2)
    
    Label(add_frame, text="Fournisseur:", font=("Arial", 12), bg='gray20', fg='white').grid(row=4, column=0, sticky='w', padx=5, pady=2)
    fournisseur_ent = ctk.CTkEntry(add_frame, width=200, font=("Arial", 12))
    fournisseur_ent.grid(row=4, column=1, padx=5, pady=2)
    
    ctk.CTkButton(add_frame, text="Ajouter Intrant", command=add_intrant).grid(row=5, columnspan=2, pady=10)

    display_frame = tk.LabelFrame(page, text="Liste des Intrants", bg='gray20', fg='white', padx=10, pady=10)
    display_frame.pack(fill='both', expand=True, padx=20, pady=10)

    intrants_tree = ttk.Treeview(display_frame, columns=("ID", "Nom", "Quantité", "Unité", "Date d'Achat", "Fournisseur"), show="headings")
    intrants_tree.heading("ID", text="ID")
    intrants_tree.heading("Nom", text="Nom Intrant")
    intrants_tree.heading("Quantité", text="Quantité")
    intrants_tree.heading("Unité", text="Unité")
    intrants_tree.heading("Date d'Achat", text="Date d'Achat")
    intrants_tree.heading("Fournisseur", text="Fournisseur")
    #intrants_tree.pack(side=tk.LEFT, fill='both', expand=True)
    intrants_tree.place(x=-10, y=0,width=1300, height=300)

    scrollbar = ttk.Scrollbar(display_frame, orient="vertical", command=intrants_tree.yview)
    scrollbar.pack(side=tk.RIGHT, fill='y')
    intrants_tree.configure(yscrollcommand=scrollbar.set)
    
    display_intrants()
    
    page.place(x=0, y=0, width=1380, height=700)

# ==================== NOUVELLE PAGE: GESTION DES VENTES ====================
def page_gestion_ventes():
    def forwaard_to_champs():
        page.destroy()
        champs.update()
        
    def fetch_produits():
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT nom_produit FROM Produits")
        produits = [row[0] for row in cursor.fetchall()]
        conn.close()
        return produits

    def fetch_acheteurs():
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT nom FROM Acheteurs")
        acheteurs = [row[0] for row in cursor.fetchall()]
        conn.close()
        return acheteurs

    def record_sale():
        produit_vendu = produit_ventes_ent.get()
        acheteur_vendu = acheteur_ventes_ent.get()
        quantite_vendue = quantite_ventes_ent.get()
        prix_total = prix_total_ent.get()
        date_vente = date_ventes_ent.get()

        if not all([produit_vendu, acheteur_vendu, quantite_vendue, prix_total, date_vente]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs de la vente.")
            return

        try:
            quantite = float(quantite_vendue)
            prix = float(prix_total)
        except ValueError:
            messagebox.showerror("Erreur", "La quantité et le prix total doivent être des nombres.")
            return
            
        # VÉRIFICATION DU STOCK AVANT LA VENTE
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT quantite FROM Stock WHERE nom_produit = ?", (produit_vendu,))
        stock_actuel = cursor.fetchone()
        
        if stock_actuel and stock_actuel[0] >= quantite:
            # Procéder à la vente et mettre à jour le stock
            nouvelle_quantite = stock_actuel[0] - quantite
            cursor.execute("UPDATE Stock SET quantite = ? WHERE nom_produit = ?", (nouvelle_quantite, produit_vendu))
            cursor.execute("INSERT INTO Ventes (produit, acheteur, quantite, prix_total, date_vente) VALUES (?, ?, ?, ?, ?)",
                       (produit_vendu, acheteur_vendu, quantite, prix, date_vente))
            conn.commit()
            messagebox.showinfo("Succès", "Vente enregistrée avec succès. Le stock a été mis à jour.")
            quantite_ventes_ent.delete(0, 'end')
            prix_total_ent.delete(0, 'end')
        else:
            messagebox.showerror("Erreur de Stock", f"Stock insuffisant pour le produit '{produit_vendu}'. Stock actuel: {stock_actuel[0] if stock_actuel else 0}.")
            
        conn.close()
        display_ventes()
        update_total_sales()

    def display_ventes():
        for item in ventes_tree.get_children():
            ventes_tree.delete(item)

        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Ventes ORDER BY date_vente DESC")
        ventes = cursor.fetchall()
        conn.close()
        
        for vente in ventes:
            ventes_tree.insert("", tk.END, values=vente)
            
    def update_total_sales():
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT SUM(prix_total) FROM Ventes")
        total = cursor.fetchone()[0]
        conn.close()
        
        if total is None:
            total = 0.0
            
        total_sales_label.configure(text=f"Total des ventes cumulées : {total:.2f} $")

    page = tk.Frame(champs, bg='gray12', bd=7)
    titre = Label(page, text="PAGE DE GESTION DES VENTES", font=("TIMES NEW ROMAN", 20),
                  bg='gray12', fg='cyan')
    titre.pack(pady=10)

    live = tk.Button(page, text='X', bd=0, bg='gray12', fg='white', font=("Arial", 13), command=forwaard_to_champs)
    live.place(x=1319, y=0, width=40)
    live.bind("<Enter>", lambda e: live.config(bg="red"))
    live.bind("<Leave>", lambda e: live.config(bg="gray12"))

    # Formulaire d'enregistrement de vente
    form_frame = tk.Frame(page, bg='gray20', padx=20, pady=20)
    form_frame.pack(pady=20)

    Label(form_frame, text="Produit vendu:", font=("Arial", 16), bg='gray20', fg='white').grid(row=0, column=0, sticky='w')
    produit_ventes_ent = ctk.CTkComboBox(form_frame, values=fetch_produits(), width=250, font=("Arial", 16))
    produit_ventes_ent.grid(row=0, column=1, padx=10, pady=5)
    
    Label(form_frame, text="Acheteur:", font=("Arial", 16), bg='gray20', fg='white').grid(row=1, column=0, sticky='w')
    acheteur_ventes_ent = ctk.CTkComboBox(form_frame, values=fetch_acheteurs(), width=250, font=("Arial", 16))
    acheteur_ventes_ent.grid(row=1, column=1, padx=10, pady=5)
    
    Label(form_frame, text="Quantité:", font=("Arial", 16), bg='gray20', fg='white').grid(row=2, column=0, sticky='w')
    quantite_ventes_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    quantite_ventes_ent.grid(row=2, column=1, padx=10, pady=5)

    Label(form_frame, text="Prix Total ($):", font=("Arial", 16), bg='gray20', fg='white').grid(row=3, column=0, sticky='w')
    prix_total_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    prix_total_ent.grid(row=3, column=1, padx=10, pady=5)
    
    Label(form_frame, text="Date (AAAA-MM-JJ):", font=("Arial", 16), bg='gray20', fg='white').grid(row=4, column=0, sticky='w')
    date_ventes_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
    date_ventes_ent.grid(row=4, column=1, padx=10, pady=5)
    date_ventes_ent.insert(0, datetime.now().strftime("%Y-%m-%d"))

    add_btn = ctk.CTkButton(form_frame, text="Enregistrer la vente", command=record_sale)
    add_btn.grid(row=5, columnspan=2, pady=10)

    # Affichage des ventes et de la sommation
    display_frame = tk.Frame(page, bg='gray20', padx=10, pady=10)
    display_frame.pack(expand=True, fill='both', padx=20, pady=10)

    ventes_tree = ttk.Treeview(display_frame, columns=("ID", "Produit", "Acheteur", "Quantité", "Prix Total", "Date"), show="headings")
    ventes_tree.heading("ID", text="ID Vente")
    ventes_tree.heading("Produit", text="Produit Vendu")
    ventes_tree.heading("Acheteur", text="Acheteur")
    ventes_tree.heading("Quantité", text="Quantité")
    ventes_tree.heading("Prix Total", text="Prix Total ($)")
    ventes_tree.heading("Date", text="Date")
    ventes_tree.pack(expand=True, fill='both')

    scrollbar = ttk.Scrollbar(display_frame, orient="vertical", command=ventes_tree.yview)
    #scrollbar.pack(side=tk.RIGHT, fill='y')
    scrollbar.place(x=1270,y=0,width=20,height=270)
    ventes_tree.configure(yscrollcommand=scrollbar.set)

    
    total_sales_label = Label(page, text="Total des ventes cumulées : 0.00 $", font=("Arial", 20), bg='gray12', fg='yellow')
    total_sales_label.place(x=0,y=0,height = 40, width = 710)

    display_ventes()
    update_total_sales()
    
    page.place(x=0, y=0, width=1360, height=700)
# ==================== FIN NOUVELLE PAGE ====================

# ==================== NOUVELLE PAGE : TABLEAU DE BORD (INVENTAIRE & FINANCES) ====================
def page_tableau_de_bord():
    def forwaard_to_champs():
        page.destroy()
        champs.update()

    def get_stock_data():
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT nom_produit, quantite FROM Stock")
        data = cursor.fetchall()
        conn.close()
        return data

    def get_financial_summary():
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        
        # Total des ventes
        cursor.execute("SELECT SUM(prix_total) FROM Ventes")
        ventes_totales = cursor.fetchone()[0] or 0.0

        # Total des dépenses (intrants)
        cursor.execute("SELECT SUM(quantite * prix_unitaire) FROM Recoltes_Ventes") # Exemple de dépenses, à adapter pour les vrais coûts d'intrants
        depenses_totales = cursor.fetchone()[0] or 0.0
        
        # Vous pouvez ajouter d'autres dépenses ici, par exemple:
        # cursor.execute("SELECT SUM(cout) FROM DépensesIntrants")
        
        benefice_net = ventes_totales - depenses_totales

        conn.close()
        return ventes_totales, depenses_totales, benefice_net

    def display_data():
        # Afficher le stock
        for item in stock_tree.get_children():
            stock_tree.delete(item)
        stock_data = get_stock_data()
        for row in stock_data:
            stock_tree.insert("", tk.END, values=row)

        # Afficher le résumé financier
        ventes, depenses, benefice = get_financial_summary()
        ventes_label.configure(text=f"Total des Ventes : {ventes:.2f} $")
        depenses_label.configure(text=f"Total des Dépenses : {depenses:.2f} $")
        benefice_label.configure(text=f"Bénéfice Net : {benefice:.2f} $")

    page = tk.Frame(champs, bg='gray12', bd=7)
    titre = Label(page, text="TABLEAU DE BORD (FINANCES & INVENTAIRE)", font=("TIMES NEW ROMAN", 20),
                  bg='gray12', fg='cyan')
    titre.pack(pady=10)

    live = tk.Button(page, text='X', bd=0, bg='gray12', fg='white', font=("Arial", 13), command=forwaard_to_champs)
    live.place(x=1319, y=0, width=40)
    live.bind("<Enter>", lambda e: live.config(bg="red"))
    live.bind("<Leave>", lambda e: live.config(bg="gray12"))

    # Section Récapitulatif Financier
    financier_frame = tk.LabelFrame(page, text="Récapitulatif Financier", bg='gray20', fg='white', padx=10, pady=10)
    financier_frame.pack(pady=20, padx=20, fill='x')
    
    ventes_label = Label(financier_frame, text="Total des Ventes : 0.00 $", font=("Arial", 18), bg='gray20', fg='green')
    ventes_label.pack(anchor='w', pady=5)
    
    depenses_label = Label(financier_frame, text="Total des Dépenses : 0.00 $", font=("Arial", 18), bg='gray20', fg='red')
    depenses_label.pack(anchor='w', pady=5)
    
    benefice_label = Label(financier_frame, text="Bénéfice Net : 0.00 $", font=("Arial", 20), bg='gray20', fg='yellow')
    benefice_label.pack(anchor='w', pady=10)

    # Section Inventaire
    stock_frame = tk.LabelFrame(page, text="Inventaire des Produits", bg='gray20', fg='white', padx=10, pady=10)
    stock_frame.pack(pady=20, padx=20, fill='both', expand=True)

    stock_tree = ttk.Treeview(stock_frame, columns=("Produit", "Quantité"), show="headings")
    stock_tree.heading("Produit", text="Produit")
    stock_tree.heading("Quantité", text="Quantité en Stock")
    stock_tree.pack(side=tk.LEFT, fill='both', expand=True)
    
    scrollbar = ttk.Scrollbar(stock_frame, orient="vertical", command=stock_tree.yview)
    scrollbar.pack(side=tk.RIGHT, fill='y')
    stock_tree.configure(yscrollcommand=scrollbar.set)
    
    display_data()

    page.place(x=0, y=0, width=2000, height=900)
# ==================== FIN NOUVELLE PAGE ====================

def page_inventaire():
    def forwaard_to_champs():
        page.destroy()
        champs.update()

    page = tk.Frame(champs, bg='gray12', bd=7)
    titre = Label(page, text="TABLEAU DE BORD ET INVENTAIRE GLOBAL", font=("TIMES NEW ROMAN", 20),
                  bg='gray12', fg='cyan')
    titre.pack(pady=10)

    live = tk.Button(page, text='X', bd=0, bg='gray12', fg='white', font=("Arial", 13), command=forwaard_to_champs)
    live.place(x=1319, y=0, width=40)
    live.bind("<Enter>", lambda e: live.config(bg="red"))
    live.bind("<Leave>", lambda e: live.config(bg="gray12"))

    notebook = ttk.Notebook(page)
    notebook.pack(expand=True, fill='both', padx=20, pady=10)

    produits_frame = tk.Frame(notebook, bg='gray20')
    notebook.add(produits_frame, text="Produits")
    
    produits_tree = ttk.Treeview(produits_frame, columns=("Nom", "ID", "Fournisseur"), show="headings")
    produits_tree.heading("Nom", text="Nom du Produit")
    produits_tree.heading("ID", text="ID du Produit")
    produits_tree.heading("Fournisseur", text="Fournisseur")
    produits_tree.pack(fill='both', expand=True, padx=10, pady=10)
    
    def display_produits():
        for item in produits_tree.get_children():
            produits_tree.delete(item)
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT nom_produit, id_produit, fournisseur FROM Produits")
        data = cursor.fetchall()
        conn.close()
        for row in data:
            produits_tree.insert("", tk.END, values=row)
    display_produits()

    recoltes_frame = tk.Frame(notebook, bg='gray20')
    notebook.add(recoltes_frame, text="Récoltes & Ventes")
    
    recoltes_tree = ttk.Treeview(recoltes_frame, columns=("ID", "Produit", "Quantité", "Prix Unitaire", "Total", "Date"), show="headings")
    recoltes_tree.heading("ID", text="ID Récolte")
    recoltes_tree.heading("Produit", text="Produit")
    recoltes_tree.heading("Quantité", text="Quantité")
    recoltes_tree.heading("Prix Unitaire", text="Prix Unitaire ($)")
    recoltes_tree.heading("Total", text="Montant Total ($)")
    recoltes_tree.heading("Date", text="Date de Récolte")
    recoltes_tree.pack(fill='both', expand=True, padx=10, pady=10)

    def display_recoltes():
        for item in recoltes_tree.get_children():
            recoltes_tree.delete(item)
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Recoltes_Ventes ORDER BY date_recolte DESC")
        data = cursor.fetchall()
        conn.close()
        for row in data:
            recoltes_tree.insert("", tk.END, values=row)
    display_recoltes()

    intrants_frame = tk.Frame(notebook, bg='gray20')
    notebook.add(intrants_frame, text="Intrants")
    
    intrants_tree = ttk.Treeview(intrants_frame, columns=("ID", "Nom", "Quantité", "Unité", "Date d'Achat", "Fournisseur"), show="headings")
    intrants_tree.heading("ID", text="ID Intrant")
    intrants_tree.heading("Nom", text="Nom Intrant")
    intrants_tree.heading("Quantité", text="Quantité")
    intrants_tree.heading("Unité", text="Unité")
    intrants_tree.heading("Date d'Achat", text="Date d'Achat")
    intrants_tree.heading("Fournisseur", text="Fournisseur")
    intrants_tree.pack(fill='both', expand=True, padx=10, pady=10)

    def display_intrants():
        for item in intrants_tree.get_children():
            intrants_tree.delete(item)
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Intrants")
        data = cursor.fetchall()
        conn.close()
        for row in data:
            intrants_tree.insert("", tk.END, values=row)
    display_intrants()

    terrains_frame = tk.Frame(notebook, bg='gray20')
    notebook.add(terrains_frame, text="Terrains")
    
    terrains_tree = ttk.Treeview(terrains_frame, columns=("ID", "Nom", "Superficie", "Unité", "Localisation"), show="headings")
    terrains_tree.heading("ID", text="ID Terrain")
    terrains_tree.heading("Nom", text="Nom du Terrain")
    terrains_tree.heading("Superficie", text="Superficie")
    terrains_tree.heading("Unité", text="Unité")
    terrains_tree.heading("Localisation", text="Localisation")
    terrains_tree.pack(fill='both', expand=True, padx=10, pady=10)
    
    def display_terrains():
        for item in terrains_tree.get_children():
            terrains_tree.delete(item)
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Terrains")
        data = cursor.fetchall()
        conn.close()
        for row in data:
            terrains_tree.insert("", tk.END, values=row)
    display_terrains()

    travailleurs_frame = tk.Frame(notebook, bg='gray20')
    notebook.add(travailleurs_frame, text="Travailleurs")

    travailleurs_tree = ttk.Treeview(travailleurs_frame, columns=("ID", "Nom", "Prénom", "Poste"), show="headings")
    travailleurs_tree.heading("ID", text="ID Travailleur")
    travailleurs_tree.heading("Nom", text="Nom")
    travailleurs_tree.heading("Prénom", text="Prénom")
    travailleurs_tree.heading("Poste", text="Poste")
    travailleurs_tree.pack(fill='both', expand=True, padx=10, pady=10)

    def display_travailleurs():
        for item in travailleurs_tree.get_children():
            travailleurs_tree.delete(item)
        conn = sqlite3.connect("my_ferme.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Travailleurs")
        data = cursor.fetchall()
        conn.close()
        for row in data:
            travailleurs_tree.insert("", tk.END, values=row)
    display_travailleurs()

    page.place(x=0, y=0, width=2000, height=900)

imframe = Frame(champs, bg='gray')

## Création et placement des boutons
y_position = 0
button_height = 690
button_width = 450
image_width = 100
image_height = 56
#

# Création d'un Canvas et d'une Scrollbar
container = Frame(imframe, bg="#f0f0f0")
#container.pack(fill="both", expand=True)
container.place(x=0, y=y_position, width=button_width, height=button_height)

canvas = Canvas(container, bg="#f0f0f0", highlightthickness=0)
scrollbar = Scrollbar(container, orient="vertical", command=canvas.yview)
scrollable_frame = Frame(canvas, bg="#fff")

# Configuration du canvas pour utiliser la scrollbar
canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

# Ajout du frame contenant les boutons dans la fenêtre du canvas
canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")


# Fonction pour mettre à jour la zone de défilement
def on_frame_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))


# Lie la fonction de mise à jour au frame
scrollable_frame.bind("<Configure>", on_frame_configure)

# Dictionnaire pour stocker les informations de chaque bouton
button_info = {
    "bt1": {"text": "                             REGISTER PRODUCTS", "path": "MY_IMAGES//colection3.png",
            "command": lambda: page_produits()},
    "bt2": {"text": "                             LISTE DE PRODUITS", "path": "MY_IMAGES/colection5.png",
            "command": lambda: liste_produits()},
    "bt3": {"text": "                             RECOLTE ET VENTE DE PRODUITS", "path": "MY_IMAGES/colection fruits.png",
            "command": lambda: page_recolte_vente()},
    "bt4": {"text": "                                 liste de travalleurs", "path": "MY_IMAGES//support-dequipe.png",
            "command": lambda: page_liste_travailleurs()},
    "bt5": {"text": "                             ACHETEURS DE PRODUITS", "path": "MY_IMAGES//acheteur.png",
            "command": lambda: page_acheteurs_produits()},
    "bt6": {"text": "                             LISTE ET ENREGISTREMENT DES TERRAINS", "path": "MY_IMAGES/terrain-de-football.png",
            "command": lambda: page_terrains_enregistrements()},
    "bt7": {"text": "                             LOGISTIQUE", "path": "MY_IMAGES/finance.png",
            "command": lambda: page_logistique()},
    "bt8": {"text": "                             INVENTAIRE GLOBAL", "path": "MY_IMAGES/inventaire.png",
            "command": lambda: page_inventaire()},
    "bt9": {"text": "                             GESTION DES VENTES", "path": "MY_IMAGES/ajouter-un-panier.png",
            "command": lambda: page_gestion_ventes()},
    "bt10": {"text": "                           TABLEAU DE BORD", "path": "MY_IMAGES/tableau-de-bord.png",
             "command": lambda: page_tableau_de_bord()},
}

images_cache = {}


def get_image(path, width, height):
    """Charge, redimensionne et met en cache l'image."""
    key = (path, width, height)
    if key in images_cache:
        return images_cache[key]

    try:
        pil_image = Image.open(path)
        pil_image = pil_image.resize((width, height), Image.Resampling.LANCZOS)
        tk_image = ImageTk.PhotoImage(pil_image)
        images_cache[key] = tk_image
        return tk_image
    except FileNotFoundError:
        print(f"Erreur: Le fichier image '{path}' n'a pas été trouvé.")
        return None


# Création et placement des boutons dans le scrollable_frame
for key, info in button_info.items():
    image = get_image(info["path"], 100, 100)

    button = Button(
        scrollable_frame,
        text=info["text"],
        image=image,
        compound=tk.LEFT,
        bg="#fff",
        bd=0,
        command=info["command"],
        padx=10,
        width=400,
        height=100
    )
    # Utilisez .pack() au lieu de .place()
    button.pack(pady=5)

    button.image = image

# Lancer la boucle principale de Tkinter

##Dictionnaire pour stocker les informations de chaque bouton
#button_info = {
#    "bt1": {"text": "REGISTER PRODUCTS", "path": "MY_IMAGES//colection3.png",
#            "command": lambda: page_produits()},
#    "bt2": {"text": "LISTE DE PRODUITS", "path": "MY_IMAGES/colection5.png",
#            "command": lambda: liste_produits()},
#    "bt3": {"text": "RECOLTE ET VENTE DE PRODUITS", "path": "MY_IMAGES/colection fruits.png",
#            "command": lambda: page_recolte_vente()},
#    "bt4": {"text": "liste de travalleurs", "path": "MY_IMAGES//support-dequipe.png",
#            "command": lambda: page_liste_travailleurs()},
#    "bt5": {"text": "ACHETEURS DE PRODUITS", "path": "MY_IMAGES//acheteur.png",
#            "command": lambda: page_acheteurs_produits()},
#    "bt6": {"text": "LISTE ET ENREGISTREMENT DES TERRAINS", "path": "MY_IMAGES/terrain-de-football.png",
#            "command": lambda: page_terrains_enregistrements()},
#    "bt7": {"text": "LOGISTIQUE", "path": "MY_IMAGES/finance.png",
#            "command": lambda: page_logistique()},
#    "bt8": {"text": "INVENTAIRE GLOBAL", "path": "MY_IMAGES/inventaire.png",
#            "command": lambda: page_inventaire()},
#    "bt9": {"text": "GESTION DES VENTES", "path": "MY_IMAGES/ajouter-un-panier.png",
#            "command": lambda: page_gestion_ventes()},
#    "bt10": {"text": "TABLEAU DE BORD", "path": "MY_IMAGES/tableau-de-bord.png",
#             "command": lambda: page_tableau_de_bord()},
#}
#
## Fonction pour charger et redimensionner l'image, et la stocker
#images_cache = {}  # Cache pour les images, pour éviter le garbage collection
#
#
#def get_image(path, width, height):
#    """Charge, redimensionne et met en cache l'image."""
#    key = (path, width, height)
#    if key in images_cache:
#        return images_cache[key]
#
#    try:
#        pil_image = Image.open(path)
#        pil_image = pil_image.resize((width, height), Image.Resampling.LANCZOS)
#        tk_image = ImageTk.PhotoImage(pil_image)
#        images_cache[key] = tk_image
#        return tk_image
#    except FileNotFoundError:
#        print(f"Erreur: Le fichier image '{path}' n'a pas été trouvé.")
#        return None
#
#
## Création et placement des boutons
#y_position = 40
#button_height = 56
#button_width = 400
#image_width = 100
#image_height = 56
#
#for key, info in button_info.items():
#    image = get_image(info["path"], image_width, image_height)
#
#    button = Button(
#        imframe,
#        text=info["text"],
#        image=image,
#        compound=tk.LEFT,  # Place l'image à gauche du texte
#        bg="#fff",
#        bd=0,
#        command=info["command"],
#        padx=10  # Ajoute un peu de padding
#    )
#    button.place(x=40, y=y_position, width=button_width, height=button_height)
#
#    # Stocke une référence à l'image sur le bouton lui-même
#    # Ceci est crucial pour éviter le garbage collection
#    button.image = image
#
#    y_position += button_height + 10  # Incrémente la position pour le bouton suivant
#
## Lancer la boucle principale de Tkinter
#

#registerbutton = Button(imframe, text="REGISTER PRODUCTS", bg="#fff", bd=0, command=page_produits)
#registerbutton.place(x=40, y=10, width=340, height=50)
#
#image_bt1 = Button(imframe, bg="cyan", bd=0, image=btimage, command=page_produits)
#image_bt1.place(x=42, y=10, width=50, height=50)
#
#chec_button = Button(imframe, text="LISTE DE PRODUITS", bg="#fff", bd=0, command=annimmee_page)
#chec_button.place(x=40, y=70, width=340, height=50)
#
#image_bt2 = Button(imframe, bg="cyan", bd=0, image=btimage, command=liste_produits)
#image_bt2.place(x=42, y=70, width=50, height=50)
#
#recolte_button = Button(imframe, text="RECOLTE ET VENTE DE PRODUITS", bg="#fff", bd=0, command=page_recolte_vente)
#recolte_button.place(x=40, y=130, width=340, height=50)
#
#image_bt3 = Button(imframe, bg="cyan", bd=0, image=btimage, command=page_recolte_vente)
#image_bt3.place(x=42, y=130, width=50, height=50)
#
#worker_button = Button(imframe, text="liste de travalleurs", bg="#fff", bd=0, command=page_liste_travailleurs)
#worker_button.place(x=40, y=190, width=340, height=50)
#
#image_bt4 = Button(imframe, bg="cyan", bd=0, image=btimage, command=page_liste_travailleurs)
#image_bt4.place(x=42, y=190, width=50, height=50)
#
#Clients_button = Button(imframe, text="ACHETEURS DE PRODUITS", bg="#fff", bd=0, command=page_acheteurs_produits)
#Clients_button.place(x=40, y=250, width=340, height=50)
#
#image_bt5 = Button(imframe, bg="cyan", bd=0, image=btimage, command=page_acheteurs_produits)
#image_bt5.place(x=42, y=250, width=50, height=50)
#
#nosterrins_button = Button(imframe, text="LISTE ET ENREGISTREMENT DES TERRAINS", bg="#fff", bd=0, command=page_terrains_enregistrements)
#nosterrins_button.place(x=40, y=310, width=340, height=50)
#
#image_bt6 = Button(imframe, bg="cyan", bd=0, image=btimage, command=page_terrains_enregistrements)
#image_bt6.place(x=42, y=310, width=50, height=50)
#
#logistic_button = Button(imframe, text="LOGISTIQUE", bg="#fff", bd=0, command=page_logistique)
#logistic_button.place(x=40, y=370, width=340, height=50)
#
#image_bt7 = Button(imframe, bg="cyan", bd=0, image=btimage, command=page_logistique)
#image_bt7.place(x=42, y=370, width=50, height=50)
#
#inventory_button = Button(imframe, text="INVENTAIRE GLOBAL", bg="#fff", bd=0, command=page_inventaire)
#inventory_button.place(x=40, y=430, width=340, height=50)
#
#image_bt8 = Button(imframe, bg="cyan", bd=0, image=btimage, command=page_inventaire)
#image_bt8.place(x=42, y=430, width=50, height=50)
#
#sales_button = Button(imframe, text="GESTION DES VENTES", bg="#fff", bd=0, command=page_gestion_ventes)
#sales_button.place(x=40, y=490, width=340, height=50)
#
#image_bt9 = Button(imframe, bg="cyan", bd=0, image=btimage, command=page_gestion_ventes)
#image_bt9.place(x=42, y=490, width=50, height=50)
#
## NOUVEAU BOUTON : TABLEAU DE BORD
#dashboard_button = Button(imframe, text="TABLEAU DE BORD", bg="#fff", bd=0, command=page_tableau_de_bord)
#dashboard_button.place(x=40, y=550, width=340, height=50)
#
#image_bt10 = Button(imframe, bg="cyan", bd=0, image=btimage, command=page_tableau_de_bord)
#image_bt10.place(x=42, y=550, width=50, height=50)

#scrollbar = ttk.Scrollbar(imframe, orient="vertical", command=label_1.yview)
#    #scrollbar.pack(expand=True, fill='both', padx=20)
#scrollbar.place(x=1320,y=0,width=20,height=700)
#label_1.configure(yscrollcommand=scrollbar.set)

imframe.place(x=903, y=0, width=500, height=1140) # Agrandir la hauteur
label_1.place(x=0, y=0, width=900, height=900)

database()
#page_liste_travailleurs()
#page_produits()
#page_recolte_vente()
#page_logistique()
#page_terrains_enregistrements()
champs.mainloop()
