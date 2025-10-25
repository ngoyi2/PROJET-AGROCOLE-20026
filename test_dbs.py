
import customtkinter as ctk
import sqlite3
from tkinter import messagebox
from datetime import datetime

# --- FONCTION POUR LIRE LA BASE DE DONNÉES ---
def get_unique_values_from_db(db_name, table_name, column_name):
    """Récupère les valeurs uniques d'une colonne spécifique dans la base de données."""
    values = []
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        # Assurez-vous que la table existe et la colonne est correcte.
        # Utilisation de DISTINCT pour obtenir des valeurs uniques.
        cursor.execute(f"SELECT DISTINCT {column_name} FROM {table_name}")
        # On récupère les résultats (chaque ligne est un tuple à un élément)
        values = [row[0] for row in cursor.fetchall() if row[0] is not None]
    except sqlite3.Error as e:
        print(f"Erreur de base de données lors de la récupération des valeurs de {column_name}: {e}")
        # Vous pouvez ajouter une valeur par défaut ou une alerte si la connexion échoue
        values = ["Erreur de chargement"] 
    finally:
        if 'conn' in locals() and conn:
            conn.close()
    
    # S'assurer qu'il y a au moins une option si le résultat est vide
    if not values:
        values = ["Aucune donnée trouvée"]
        
    return values

# --- CLASSE DE L'APPLICATION (SIMPLIFIÉE) ---
class App(ctk.CTk): 
    def __init__(self):
        super().__init__()
        # ... (initialisation de la fenêtre principale)
        self.title("Application Ferme")
        self.geometry("800x600")
        
        # Bouton d'exemple pour ouvrir la fenêtre d'ajout
        btn = ctk.CTkButton(self, text="Ouvrir fenêtre d'ajout", command=self.open_add_window)
        btn.pack(pady=20)
        
        self.display_data() # Pour éviter une erreur si elle est appelée dans add_data

    def open_add_window(self):
        # 1. RÉCUPÉRATION DES DONNÉES DE LA DB AVANT DE CRÉER LA FENÊTRE
        # Note: J'ai supposé que 'Total Hectares' se trouve dans la table 'Emplacement' 
        # et 'nom_produit' dans une autre table 'Produits' (ou dans 'Emplacement' si vous n'avez pas de table séparée).

        # Option 1: 'Total Hectares' depuis la colonne 'Total_Hectares' de la table 'Emplacement'
        hectares_options = get_unique_values_from_db(
            "my_ferme.db", "Emplacement", "Total_Hectares"
        )
        # Option 2: 'nom_produit' depuis la table 'Produits' (ou 'Emplacement')
        # Si vous avez une table de produits :
        # produits_options = get_unique_values_from_db("my_ferme.db", "Produits", "Nom")
        # Si vous utilisez la table d'emplacement :
        produits_options = get_unique_values_from_db(
            "my_ferme.db", "Emplacement", "nom_produit"
        )
        
        # --- Création de la fenêtre (le reste du code) ---
        add_window = ctk.CTkToplevel(self)
        add_window.title("Ajouter une nouvelle donnée")
        add_window.geometry("500x750+200")
        add_window.resizable(True, True)
        add_window.grab_set()

        scrollable_frame = ctk.CTkScrollableFrame(add_window, fg_color="gray12")
        scrollable_frame.pack(fill="both", expand=True, padx=10, pady=10)

        all_fields = [
            "Total Hectares", "nom_produit", "Total Hectares a Exploiter", "PH du Secteur", "Surface", 
            "Kg de semance/hectare", "N° Mesure d'engrais", "RECOLTE ENVISAGEE", "RECOLTE REELLE",
            "Depenses a effectuer", "Detail sur les Depenses", "Date"
        ]

        self.entries = {}
        self.comboboxes = {} 

        for text in all_fields:
            label = ctk.CTkLabel(scrollable_frame, text=text, font=("Arial", 12))
            label.pack(pady=5, padx=1, anchor="w")

            if text == "Total Hectares":
                combobox = ctk.CTkComboBox(scrollable_frame, values=hectares_options, width=450)
                combobox.set(hectares_options[0]) 
                combobox.pack(pady=5, padx=10)
                self.comboboxes[text] = combobox
            elif text == "nom_produit":
                combobox = ctk.CTkComboBox(scrollable_frame, values=produits_options, width=450)
                combobox.set(produits_options[0]) 
                combobox.pack(pady=5, padx=10)
                self.comboboxes[text] = combobox
            elif text == "Date":
                current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                date_entry = ctk.CTkEntry(scrollable_frame, width=450)
                date_entry.insert(0, current_datetime)
                date_entry.configure(state="readonly")
                date_entry.pack(pady=5, padx=10)
                self.entries[text] = date_entry 
            else:
                entry = ctk.CTkEntry(scrollable_frame, width=450)
                entry.pack(pady=5, padx=10)
                self.entries[text] = entry

        add_button = ctk.CTkButton(scrollable_frame, text="Ajouter", command=lambda: self.add_data(add_window), height=40)
        add_button.pack(pady=20, padx=10)


    def add_data(self, window):
        """Ajoute les nouvelles données à la base de données."""
        
        # Récupération des valeurs des ComboBox
        total_hectares = self.comboboxes["Total Hectares"].get()
        produits = self.comboboxes["nom_produit"].get()
        
        # Récupération des autres valeurs
        total_hectares_exploiter = self.entries["Total Hectares a Exploiter"].get()
        ph = self.entries["PH du Secteur"].get()
        surface = self.entries["Surface"].get()
        semence_kg = self.entries["Kg de semance/hectare"].get()
        mesure_angree = self.entries["N° Mesure d'engrais"].get()
        recolte_envisagee = self.entries["RECOLTE ENVISAGEE"].get()
        recolte_reelle = self.entries["RECOLTE REELLE"].get()
        depenses = self.entries["Depenses a effectuer"].get()
        details_depenses = self.entries["Detail sur les Depenses"].get()
        date = self.entries["Date"].get()

        try:
            conn = sqlite3.connect("my_ferme.db")
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO Emplacement (Total_Hectares, TotalHectares_a_Exploiter, PH_du_Secteur, nom_produit, Surface, Kg_de_semance_hectare, N_mesure_d_angree, RECOLTE_ENVISAGEE, RECOLTEREEL, Depences_effectuer, Detail_sur_les_Depences, Date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (total_hectares, total_hectares_exploiter, ph, produits, surface, semence_kg, mesure_angree,
                  recolte_envisagee, recolte_reelle, depenses, details_depenses, date))
            conn.commit()
            conn.close()
            messagebox.showinfo("Succès", "Donnée ajoutée avec succès.")
            # self.display_data() 
            window.destroy()
        except Exception as e:
            messagebox.showerror("Erreur", f"Une erreur est survenue lors de l'ajout: {e}")

    # Ceci est juste pour la simulation (supprimez si elle existe)
    def display_data(self):
        pass

# Exemple d'exécution (assurez-vous d'avoir une DB nommée 'my_ferme.db' avec une table 'Emplacement')
if __name__ == "__main__":
    # --- Création d'une base de données de test si elle n'existe pas ---
    conn = sqlite3.connect("my_ferme.db")
    cursor = conn.cursor()
    # Créer la table Emplacement (si elle n'existe pas)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Emplacement (
            id INTEGER PRIMARY KEY,
            Total_Hectares TEXT,
            TotalHectares_a_Exploiter TEXT,
            PH_du_Secteur TEXT,
            nom_produit TEXT,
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
    # Insérer des données de test pour que les ComboBox aient des valeurs
    cursor.execute("INSERT OR IGNORE INTO Emplacement (id, Total_Hectares, nom_produit) VALUES (1, '10', 'Maïs')")
    cursor.execute("INSERT OR IGNORE INTO Emplacement (id, Total_Hectares, nom_produit) VALUES (2, '50', 'Riz')")
    cursor.execute("INSERT OR IGNORE INTO Emplacement (id, Total_Hectares, nom_produit) VALUES (3, '10', 'Manioc')")
    conn.commit()
    conn.close()
    # ----------------------------------------------------------------

    app = App()
    app.mainloop()
