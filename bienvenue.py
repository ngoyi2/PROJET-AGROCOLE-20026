import tkinter as tk
from tkinter import ttk, messagebox
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors

import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
import customtkinter as ctk
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# --- Classe pour la gestion de la base de données ---
class DatabaseManager:
    """Gère toutes les interactions avec la base de données."""

    def __init__(self, db_name="my_ferme.db"):
        self.db_name = db_name
        self.create_tables()

    def create_tables(self):
        """Crée ou met à jour les tables de la base de données."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()

            # Création des tables existantes
            cursor.execute(
                """ CREATE TABLE IF NOT EXISTS Produits(nom_produit text, id_produit text, fournisseur text)""")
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
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Stock 
                (
                    nom_produit TEXT PRIMARY KEY,
                    quantite REAL,
                    FOREIGN KEY (nom_produit) REFERENCES Produits(nom_produit)
                )
            """)
            # Ajout de la table Dépenses si elle n'existe pas
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Depenses (
                    id_depense INTEGER PRIMARY KEY AUTOINCREMENT,
                    libelle TEXT,
                    montant REAL,
                    date TEXT
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Emplacement
            (   investissement REAL,
                Total_Hectares TEXT, 
                TotalHectares_a_Exploiter TEXT, 
                PH_du_Secteur TEXT, 
                Produits_a_Exploiter TEXT,  
                Surface TEXT,
                Kg_de_semance_hectare TEXT, 
                N_mesure_d_angree TEXT,
                RECOLTE_ENVISAGEE TEXT, 
                RECOLTEREEL TEXT, 
                Depences_effectuer TEXT, 
                Detail_sur_les_Depences TEXT, 
                Date TEXT
            )
            """)

            # Création ou mise à jour de la table Recoltes_Ventes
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

            cursor.execute("PRAGMA table_info(Recoltes_Ventes)")
            columns = [column[1] for column in cursor.fetchall()]
            if 'type' not in columns:
                cursor.execute("ALTER TABLE Recoltes_Ventes ADD COLUMN type TEXT DEFAULT 'recolte'")

            conn.commit()
        except sqlite3.Error as e:
            print(f"Erreur de Base de Données lors de la création des tables: {e}")
        finally:
            conn.close()

    def fetch_produits(self):
        """Récupère tous les produits disponibles."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT nom_produit FROM Produits")
        produits = [row[0] for row in cursor.fetchall()]
        conn.close()
        return produits

    def add_recolte_transaction(self, nom_produit, quantite, prix_unitaire, montant_total, date):
        """Enregistre une récolte et met à jour le stock."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO Recoltes_Ventes (nom_produit, quantite, prix_unitaire, montant_total, date_recolte)
                VALUES (?, ?, ?, ?, ?)
            """, (nom_produit, quantite, prix_unitaire, montant_total, date))

            cursor.execute("SELECT quantite FROM Stock WHERE nom_produit = ?", (nom_produit,))
            result = cursor.fetchone()
            if result:
                nouvelle_quantite = result[0] + quantite
                cursor.execute("UPDATE Stock SET quantite = ? WHERE nom_produit = ?", (nouvelle_quantite, nom_produit))
            else:
                cursor.execute("INSERT INTO Stock (nom_produit, quantite) VALUES (?, ?)", (nom_produit, quantite))

            conn.commit()
            return True
        except sqlite3.Error as e:
            messagebox.showerror("Erreur de Base de Données", f"Erreur lors de l'enregistrement de la récolte: {e}")
            return False
        finally:
            conn.close()

    def add_vente_transaction(self, nom_produit, quantite, prix_unitaire, montant_total, date):
        """Enregistre une vente et met à jour le stock."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()

            cursor.execute("SELECT quantite FROM Stock WHERE nom_produit = ?", (nom_produit,))
            result = cursor.fetchone()
            if not result or result[0] < quantite:
                messagebox.showerror("Erreur de Stock", "Stock insuffisant pour cette vente.")
                return False

            nouvelle_quantite = result[0] - quantite
            cursor.execute("UPDATE Stock SET quantite = ? WHERE nom_produit = ?", (nouvelle_quantite, nom_produit))

            cursor.execute("""
                INSERT INTO Recoltes_Ventes (nom_produit, quantite, prix_unitaire, montant_total, date_recolte, type)
                VALUES (?, ?, ?, ?, ?, 'vente')
            """, (nom_produit, -quantite, prix_unitaire, montant_total, date))

            conn.commit()
            return True
        except sqlite3.Error as e:
            messagebox.showerror("Erreur de Base de Données", f"Erreur lors de l'enregistrement de la vente: {e}")
            return False
        finally:
            conn.close()

    def get_all_recoltes_ventes(self):
        """Récupère toutes les entrées de récoltes et de ventes."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id_recolte, nom_produit, quantite, prix_unitaire, montant_total, date_recolte, type FROM Recoltes_Ventes ORDER BY date_recolte DESC")
        data = cursor.fetchall()
        conn.close()
        return data

    def get_all_stocks(self):
        """Récupère tous les stocks de produits."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT nom_produit, quantite FROM Stock")
        data = cursor.fetchall()
        conn.close()
        return data

    def delete_entry(self, entry_id, nom_produit, quantite, entry_type):
        """Supprime une entrée et met à jour le stock."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()

            cursor.execute("SELECT quantite FROM Stock WHERE nom_produit = ?", (nom_produit,))
            current_stock = cursor.fetchone()[0]

            if entry_type == 'vente':
                new_stock = current_stock - quantite
            else:
                new_stock = current_stock - quantite

            cursor.execute("UPDATE Stock SET quantite = ? WHERE nom_produit = ?", (new_stock, nom_produit))

            cursor.execute("DELETE FROM Recoltes_Ventes WHERE id_recolte = ?", (entry_id,))

            conn.commit()
            return True
        except sqlite3.Error as e:
            messagebox.showerror("Erreur de Base de Données", f"Erreur lors de la suppression: {e}")
            return False
        finally:
            conn.close()

    def get_recoltes_ventes_by_product(self):
        """Récupère les totaux de récoltes et de ventes par produit pour le graphique."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT nom_produit, 
                   SUM(CASE WHEN type = 'recolte' THEN quantite ELSE 0 END) AS recolte_totale,
                   SUM(CASE WHEN type = 'vente' THEN -quantite ELSE 0 END) AS vente_totale
            FROM Recoltes_Ventes
            GROUP BY nom_produit
            ORDER BY recolte_totale DESC
        """)
        data = cursor.fetchall()
        conn.close()
        return data

    def add_depense(self, libelle, montant, date):
        """Ajoute une dépense à la table Depenses."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            cursor.execute("INSERT INTO Depenses (libelle, montant, date) VALUES (?, ?, ?)", (libelle, montant, date))
            conn.commit()
            return True
        except sqlite3.Error as e:
            messagebox.showerror("Erreur de Base de Données", f"Erreur lors de l'ajout de la dépense: {e}")
            return False
        finally:
            conn.close()

    def get_total_ventes(self):
        """Calcule et retourne le total des ventes."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT SUM(montant_total) FROM Recoltes_Ventes WHERE type = 'vente'")
        total = cursor.fetchone()[0]
        conn.close()
        return total if total else 0

    def get_total_depenses(self):
        """Calcule et retourne le total des dépenses."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT SUM(montant) FROM Depenses")
        total = cursor.fetchone()[0]
        conn.close()
        return total if total else 0

    def get_total_recoltes(self):
        """Calcule et retourne la valeur totale des récoltes."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT SUM(montant_total) FROM Recoltes_Ventes WHERE type = 'recolte'")
        total = cursor.fetchone()[0]
        conn.close()
        return total if total else 0


# --- Classe pour l'interface utilisateur du Tableau de Bord ---
class TableauDeBordGlobal:
    """Gère l'interface graphique du tableau de bord global."""

    def __init__(self, parent, db, back_to_recolte_vente_callback):
        self.parent = parent
        self.db = db
        self.back_to_recolte_vente_callback = back_to_recolte_vente_callback
        self.page = tk.Frame(parent, bg='gray12', bd=7)
        self.create_widgets()

    def create_widgets(self):
        """Crée les widgets pour le tableau de bord."""
        titre = tk.Label(self.page, text="TABLEAU DE BORD GLOBAL", font=("TIMES NEW ROMAN", 20, "bold"),
                         bg='gray12', fg='cyan')
        titre.pack(pady=20)

        back_btn = ctk.CTkButton(self.page, text="Retour", command=self.back_to_recolte_vente_callback)
        back_btn.place(x=10, y=10)

        main_frame = tk.Frame(self.page, bg='gray12')
        main_frame.pack(fill='both', expand=True, padx=70, pady=20)

        # Cadre pour les indicateurs financiers
        indicators_frame = ctk.CTkFrame(main_frame, fg_color='gray20')
        indicators_frame.pack(fill='x', pady=20)

        ctk.CTkLabel(indicators_frame, text="Indicateurs Financiers", font=("Arial", 18, "bold"),
                     text_color='white').pack(pady=5)

        self.total_ventes_label = ctk.CTkLabel(indicators_frame, text="Total Ventes: 0.00 fc", font=("Arial", 16),
                                               text_color='white')
        self.total_ventes_label.pack(anchor='w', pady=5, padx=10)

        self.total_depenses_label = ctk.CTkLabel(indicators_frame, text="Total Dépenses: 0.00 fc", font=("Arial", 16),
                                                 text_color='white')
        self.total_depenses_label.pack(anchor='w', pady=5, padx=10)

        self.benefice_net_label = ctk.CTkLabel(indicators_frame, text="Bénéfice Net: 0.00 fc",
                                               font=("Arial", 16, "bold"))
        self.benefice_net_label.pack(anchor='w', pady=10, padx=10)

        # Cadre pour l'ajout de dépenses
        depense_frame = ctk.CTkFrame(main_frame, fg_color='gray20')
        depense_frame.pack(fill='x', pady=20)

        ctk.CTkLabel(depense_frame, text="Enregistrer une Dépense", font=("Arial", 18, "bold"),
                     text_color='white').pack(pady=5)

        form_depense_frame = ctk.CTkFrame(depense_frame, fg_color='gray20')
        form_depense_frame.pack()

        ctk.CTkLabel(form_depense_frame, text="Libellé:", font=("Arial", 14), text_color='white').grid(row=0, column=0,
                                                                                                       sticky='w',
                                                                                                       padx=5)
        self.libelle_entry = ctk.CTkEntry(form_depense_frame, width=200, font=("Arial", 14))
        self.libelle_entry.grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkLabel(form_depense_frame, text="Montant (fc):", font=("Arial", 14), text_color='white').grid(row=1,
                                                                                                           column=0,
                                                                                                           sticky='w',
                                                                                                           padx=5)
        self.montant_entry = ctk.CTkEntry(form_depense_frame, width=200, font=("Arial", 14))
        self.montant_entry.grid(row=1, column=1, padx=5, pady=5)

        ctk.CTkLabel(form_depense_frame, text="Date (AAAA-MM-JJ):", font=("Arial", 14), text_color='white').grid(row=2,
                                                                                                                 column=0,
                                                                                                                 sticky='w',
                                                                                                                 padx=5)
        self.date_depense_entry = ctk.CTkEntry(form_depense_frame, width=200, font=("Arial", 14))
        self.date_depense_entry.grid(row=2, column=1, padx=5, pady=5)
        self.date_depense_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))

        add_depense_btn = ctk.CTkButton(depense_frame, text="Ajouter Dépense", command=self.add_depense_to_db,
                                        fg_color="blue")
        add_depense_btn.pack(pady=10)

        self.update_indicators()

    def update_indicators(self):
        """Met à jour les labels avec les données de la base de données."""
        total_ventes = self.db.get_total_ventes()
        total_depenses = self.db.get_total_depenses()
        benefice_net = total_ventes - total_depenses

        self.total_ventes_label.configure(text=f"Total Ventes: {total_ventes:.2f} fc")
        self.total_depenses_label.configure(text=f"Total Dépenses: {total_depenses:.2f} fc")

        # Changement de couleur du bénéfice net en fonction du résultat
        if benefice_net >= 0:
            self.benefice_net_label.configure(text=f"Bénéfice Net: {benefice_net:.2f} $", text_color='green')
        else:
            self.benefice_net_label.configure(text=f"Perte Nette: {abs(benefice_net):.2f} $", text_color='red')

    def add_depense_to_db(self):
        """Récupère les données du formulaire et les ajoute à la base de données."""
        libelle = self.libelle_entry.get()
        montant_str = self.montant_entry.get()
        date = self.date_depense_entry.get()

        if not all([libelle, montant_str, date]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs de dépense.")
            return

        try:
            montant = float(montant_str)
            if montant <= 0:
                messagebox.showerror("Erreur", "Le montant doit être un nombre positif.")
                return
        except ValueError:
            messagebox.showerror("Erreur", "Le montant doit être un nombre.")
            return

        try:
            datetime.strptime(date, '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Erreur", "Format de date invalide. Utilisez AAAA-MM-JJ.")
            return

        if self.db.add_depense(libelle, montant, date):
            messagebox.showinfo("Succès", "Dépense enregistrée avec succès.")
            self.libelle_entry.delete(0, tk.END)
            self.montant_entry.delete(0, tk.END)
            self.date_depense_entry.delete(0, tk.END)
            self.date_depense_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
            self.update_indicators()

    def place(self, **kwargs):
        self.page.place(**kwargs)


# --- Classe pour l'interface utilisateur de la page de récolte et vente (modifiée) ---
class RecolteVentePage:
    """Gère l'interface graphique de la page de récolte et vente."""

    def __init__(self, parent, db, forward_to_champs_callback, forward_to_dashboard_callback):
        self.parent = parent
        self.db = db
        self.forward_to_champs_callback = forward_to_champs_callback
        self.forward_to_dashboard_callback = forward_to_dashboard_callback
        self.page = tk.Frame(parent, bg='gray12', bd=7)
        self.create_widgets()

    def create_widgets(self):
        """Crée et positionne tous les widgets de la page."""
        titre = tk.Label(self.page, text="PAGE DE GESTION DES RÉCOLTES ET VENTES", font=("TIMES NEW ROMAN", 20),
                         bg='gray12', fg='cyan')
        titre.pack(pady=10)

        # Ajout du bouton pour naviguer vers le tableau de bord
        dashboard_btn = ctk.CTkButton(self.page, text="Tableau de Bord", command=self.forward_to_dashboard_callback)
        dashboard_btn.place(x=10, y=10)

        live = tk.Button(self.page, text='X', bd=0, bg='gray12', fg='white', font=("Arial", 13),
                         command=self.forward_to_champs_callback)
        live.place(x=1319, y=0, width=40)
        live.bind("<Enter>", lambda e: live.config(bg="red"))
        live.bind("<Leave>", lambda e: live.config(bg="gray12"))

        main_frame = tk.Frame(self.page, bg='gray12')
        main_frame.pack(expand=True, fill='both', padx=20, pady=10)

        left_frame = tk.Frame(main_frame, bg='gray12')
        left_frame.pack(side=tk.LEFT, fill='y', padx=(0, 20))

        form_frame = tk.Frame(left_frame, bg='gray20', padx=20, pady=20)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Nouvelle Opération", font=("Arial", 18, "bold"), bg='gray20', fg='white').grid(row=0,
                                                                                                                  columnspan=2,
                                                                                                                  pady=(
                                                                                                                      0,
                                                                                                                      10))

        tk.Label(form_frame, text="Produit:", font=("Arial", 16), bg='gray20', fg='white').grid(row=1, column=0,
                                                                                                sticky='w')
        self.produit_ent = ctk.CTkComboBox(form_frame, values=self.db.fetch_produits(), width=250, font=("Arial", 16))
        self.produit_ent.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(form_frame, text="Quantité (kg/unité):", font=("Arial", 16), bg='gray20', fg='white').grid(row=2,
                                                                                                            column=0,
                                                                                                            sticky='w')
        self.quantite_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
        self.quantite_ent.grid(row=2, column=1, padx=10, pady=5)
        self.quantite_ent.bind("<KeyRelease>", self.calculate_total_amount)

        tk.Label(form_frame, text="Prix Unitaire ($):", font=("Arial", 16), bg='gray20', fg='white').grid(row=3,
                                                                                                          column=0,
                                                                                                          sticky='w')
        self.prix_unitaire_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
        self.prix_unitaire_ent.grid(row=3, column=1, padx=10, pady=5)
        self.prix_unitaire_ent.bind("<KeyRelease>", self.calculate_total_amount)

        self.montant_total_label = tk.Label(form_frame, text="Montant Total: 0.00 $", font=("Arial", 16), bg='gray20',
                                            fg='white')
        self.montant_total_label.grid(row=4, column=0, columnspan=2, pady=5)

        tk.Label(form_frame, text="Date (AAAA-MM-JJ):", font=("Arial", 16), bg='gray20', fg='white').grid(row=5,
                                                                                                          column=0,
                                                                                                          sticky='w')
        self.date_ent = ctk.CTkEntry(form_frame, width=250, font=("Arial", 16))
        self.date_ent.grid(row=5, column=1, padx=10, pady=5)
        self.date_ent.insert(0, datetime.now().strftime('%Y-%m-%d'))

        button_frame = tk.Frame(form_frame, bg='gray20')
        button_frame.grid(row=6, columnspan=2, pady=10)

        add_recolte_btn = ctk.CTkButton(button_frame, text="Enregistrer Récolte", command=self.add_recolte,
                                        fg_color="green")
        add_recolte_btn.pack(side=tk.LEFT, padx=5)

        add_vente_btn = ctk.CTkButton(button_frame, text="Enregistrer Vente", command=self.add_vente, fg_color="red")
        add_vente_btn.pack(side=tk.LEFT, padx=5)

        stock_display_frame = tk.Frame(left_frame, bg='gray20', padx=10, pady=10)
        stock_display_frame.pack(pady=10, fill='both', expand=True)

        tk.Label(stock_display_frame, text="Stock Actuel", font=("Arial", 18, "bold"), bg='gray20', fg='white').pack(
            pady=(0, 10))

        self.stock_tree = ttk.Treeview(stock_display_frame, columns=("Produit", "Quantité"), show="headings")
        self.stock_tree.heading("Produit", text="Produit")
        self.stock_tree.heading("Quantité", text="Quantité (kg/unité)")
        self.stock_tree.pack(expand=True, fill='both')

        right_frame = tk.Frame(main_frame, bg='gray12')
        right_frame.pack(side=tk.RIGHT, fill='both', expand=True)

        # Conteneur pour le Treeview et le bouton de suppression
        history_frame = tk.Frame(right_frame, bg='gray12')
        history_frame.pack(side=tk.TOP, fill='both', expand=True, padx=10, pady=10)

        tk.Label(history_frame, text="Historique des Récoltes et Ventes", font=("Arial", 18, "bold"), bg='gray12',
                 fg='white').pack(pady=(0, 10))

        recolte_container = tk.Frame(history_frame, bg='gray20')
        recolte_container.pack(fill='both', expand=True)

        style = ttk.Style()
        style.theme_use('default')
        style.configure("Invisible.Vertical.TScrollbar",
                        background="gray20",
                        troughcolor="gray20",
                        arrowcolor="gray20",
                        bordercolor="gray20")

        self.recolte_tree = ttk.Treeview(recolte_container,
                                         columns=("ID", "Produit", "Quantité", "Prix Unitaire", "Total", "Date",
                                                  "Type"),
                                         show="headings")

        # Ajustement des largeurs de colonne pour Treeview
        columns_widths = {"ID": 40, "Produit": 100, "Quantité": 80, "Prix Unitaire": 80, "Total": 80, "Date": 100,
                          "Type": 60}
        for col, width in columns_widths.items():
            self.recolte_tree.heading(col, text=col.replace(" Unitaire", "").replace("Total", "").replace("Date",
                                                                                                          "Date").strip(),
                                      command=lambda c=col: self.sort_column(self.recolte_tree, c, False))
            self.recolte_tree.column(col, width=width, stretch=tk.NO)

        scrollbar = ttk.Scrollbar(recolte_container, orient="vertical", command=self.recolte_tree.yview,
                                  style="Invisible.Vertical.TScrollbar")
        self.recolte_tree.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y,padx=40)
        self.recolte_tree.pack(side=tk.LEFT, fill='both', expand=True,padx=0)

        self.recolte_tree.tag_configure('vente', background='lightcoral', foreground='white')

        delete_btn = ctk.CTkButton(history_frame, text="Supprimer la sélection", command=self.delete_entry,
                                   fg_color="firebrick")
        delete_btn.pack(pady=10)

        self.chart_frame = tk.Frame(right_frame, bg='#333333')
        self.chart_frame.pack(side=tk.BOTTOM, pady=20, padx=10, fill='x')
        self.create_chart()

        self.display_all_data()

    def calculate_total_amount(self, event=None):
        try:
            quantite = float(self.quantite_ent.get())
            prix = float(self.prix_unitaire_ent.get())
            montant_total = quantite * prix
            self.montant_total_label.configure(text=f"Montant Total: {montant_total:.2f} $")
        except ValueError:
            self.montant_total_label.configure(text="Montant Total: 0.00 $")

    def validate_inputs(self):
        nom_produit = self.produit_ent.get()
        quantite_str = self.quantite_ent.get()
        prix_unitaire_str = self.prix_unitaire_ent.get()
        date = self.date_ent.get()

        if not all([nom_produit, quantite_str, prix_unitaire_str, date]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs.")
            return None, None, None, None, None

        try:
            quantite = float(quantite_str)
            prix_unitaire = float(prix_unitaire_str)
            if quantite <= 0 or prix_unitaire <= 0:
                messagebox.showerror("Erreur", "La quantité et le prix unitaire doivent être des nombres positifs.")
                return None, None, None, None, None
            montant_total = quantite * prix_unitaire
        except ValueError:
            messagebox.showerror("Erreur", "La quantité et le prix unitaire doivent être des nombres.")
            return None, None, None, None, None

        try:
            datetime.strptime(date, '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Erreur", "Format de date invalide. Utilisez AAAA-MM-JJ.")
            return None, None, None, None, None

        return nom_produit, quantite, prix_unitaire, montant_total, date

    def add_recolte(self):
        nom_produit, quantite, prix_unitaire, montant_total, date = self.validate_inputs()
        if nom_produit is None: return

        if self.db.add_recolte_transaction(nom_produit, quantite, prix_unitaire, montant_total, date):
            messagebox.showinfo("Succès", "Récolte enregistrée avec succès. Le stock a été mis à jour.")
            self.clear_form()
            self.display_all_data()

    def add_vente(self):
        nom_produit, quantite, prix_unitaire, montant_total, date = self.validate_inputs()
        if nom_produit is None: return

        if self.db.add_vente_transaction(nom_produit, quantite, prix_unitaire, montant_total, date):
            messagebox.showinfo("Succès", "Vente enregistrée avec succès. Le stock a été mis à jour.")
            self.clear_form()
            self.display_all_data()

    def delete_entry(self):
        selected_item = self.recolte_tree.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner une entrée à supprimer.")
            return

        item_values = self.recolte_tree.item(selected_item, 'values')
        entry_id, nom_produit, quantite, _, _, _, entry_type = item_values

        if messagebox.askyesno("Confirmation", "Êtes-vous sûr de vouloir supprimer cette entrée ?"):
            if self.db.delete_entry(entry_id, nom_produit, float(quantite), entry_type):
                messagebox.showinfo("Succès", "Entrée supprimée avec succès.")
                self.display_all_data()

    def display_all_data(self):
        self.display_recoltes()
        self.display_stocks()
        self.update_chart()

    def display_recoltes(self):
        for item in self.recolte_tree.get_children():
            self.recolte_tree.delete(item)

        recoltes_ventes = self.db.get_all_recoltes_ventes()
        for row in recoltes_ventes:
            if row[6] == 'vente':
                self.recolte_tree.insert("", tk.END, values=row, tags=('vente',))
            else:
                self.recolte_tree.insert("", tk.END, values=row)

    def display_stocks(self):
        for item in self.stock_tree.get_children():
            self.stock_tree.delete(item)

        stocks = self.db.get_all_stocks()
        for stock in stocks:
            self.stock_tree.insert("", tk.END, values=stock)

    def sort_column(self, tree, col, reverse):
        l = [(tree.set(k, col), k) for k in tree.get_children('')]

        try:
            l.sort(key=lambda t: float(t[0]), reverse=reverse)
        except ValueError:
            l.sort(key=lambda t: t[0], reverse=reverse)

        for index, (val, k) in enumerate(l):
            tree.move(k, '', index)

        tree.heading(col, command=lambda: self.sort_column(tree, col, not reverse))

    def clear_form(self):
        self.quantite_ent.delete(0, tk.END)
        self.prix_unitaire_ent.delete(0, tk.END)
        self.montant_total_label.configure(text="Montant Total: 0.00 $")
        self.date_ent.delete(0, tk.END)
        self.date_ent.insert(0, datetime.now().strftime('%Y-%m-%d'))

    def create_chart(self):
        self.fig, self.ax = plt.subplots(figsize=(6, 4), facecolor='#333333')
        self.fig.patch.set_facecolor('#333333')
        self.ax.set_facecolor('#1F1F1F')

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.chart_frame)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.pack(expand=True, fill='both')
        self.update_chart()

    def update_chart(self):
        self.ax.clear()
        data = self.db.get_recoltes_ventes_by_product()

        # On affiche uniquement les 10 premiers produits les plus vendus ou récoltés
        data = data[:10]

        if not data:
            self.ax.text(0.5, 0.5, "Pas de données de ventes/récoltes pour le moment.",
                         ha='center', va='center', color='white', wrap=True)
            self.ax.set_xticks([])
            self.ax.set_yticks([])
            self.fig.canvas.draw()
            return

        produits = [row[0] for row in data]
        recoltes = [row[1] for row in data]
        ventes = [row[2] for row in data]

        bar_width = 0.35
        index = range(len(produits))

        self.ax.bar(index, recoltes, bar_width, label='Récoltes', color='green')
        self.ax.bar([i + bar_width for i in index], ventes, bar_width, label='Ventes', color='red')

        self.ax.set_xlabel('Produits', color='white')
        self.ax.set_ylabel('Quantité (kg/unité)', color='white')
        self.ax.set_title('Top 10 des Récoltes et Ventes', color='cyan')
        self.ax.set_xticks([i + bar_width / 2 for i in index])
        self.ax.set_xticklabels(produits, rotation=45, ha="right", color='white')
        self.ax.legend()

        self.ax.tick_params(axis='x', colors='white')
        self.ax.tick_params(axis='y', colors='white')
        self.ax.spines['left'].set_color('white')
        self.ax.spines['bottom'].set_color('white')

        self.fig.tight_layout()
        self.fig.canvas.draw()

    def place(self, **kwargs):
        self.page.place(**kwargs)


# --- Classe pour la gestion des pages ---
class PageManager:
    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.pages = {}
        self.current_page = None
        self.create_pages()
        self.show_page("recolte_vente")

    def create_pages(self):
        self.pages["recolte_vente"] = RecolteVentePage(self.root, self.db,
                                                       self.back_to_main_menu, self.show_dashboard)
        self.pages["dashboard"] = TableauDeBordGlobal(self.root, self.db, self.show_recolte_vente)

    def show_page(self, page_name):
        if self.current_page:
            # Correction: Appeler place_forget() sur le widget 'page' de l'instance
            self.current_page.page.place_forget()

        page = self.pages[page_name]
        # Correction: Appeler place() sur le widget 'page' de l'instance
        page.page.place(x=0, y=0, width=1450, height=700)
        self.current_page = page

    def show_dashboard(self):
        self.pages["dashboard"].update_indicators()
        self.show_page("dashboard")

    def show_recolte_vente(self):
        self.pages["recolte_vente"].display_all_data()
        self.show_page("recolte_vente")

    def back_to_main_menu(self):
        self.root.destroy()


# --- Fonction principale pour lancer l'application ---
def main():
    """Fonction principale pour initialiser et lancer l'application."""
    root = ctk.CTk()
    root.geometry("1450x700")
    root.title("Application Agricole")

    db_manager = DatabaseManager()
    page_manager = PageManager(root, db_manager)

    root.mainloop()


# Exécuter l'application
if __name__ == '__main__':
    main()