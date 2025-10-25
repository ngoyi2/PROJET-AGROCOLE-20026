je veu juste que le total hectare et nom produit soit de combobox et que l'heure soi automatique: def gestion_ferm():
   class FermeApp(ctk.CTk):
       def __init__(self):
           super().__init__()
           self.title("Application de Gestion de Ferme")
           self.geometry("2000x700+40")
           self.configure(bg='gray12')

           # Initialize the database
           #self.init_db()

           # Configure main window grid layout
           self.grid_columnconfigure(0, weight=1)
           self.grid_rowconfigure(0, weight=1)

           # Main frame for the application content
           self.main_frame = ctk.CTkFrame(self, bg_color='gray12', fg_color='gray12')
           self.main_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

           # Configure the grid within the main frame
           self.main_frame.grid_columnconfigure(0, weight=1)  # Treeview column
           self.main_frame.grid_columnconfigure(1, weight=0)  # Buttons column
           self.main_frame.grid_rowconfigure(0, weight=0)
           self.main_frame.grid_rowconfigure(1, weight=1)

           # Title
           titre = ctk.CTkLabel(self.main_frame, text="DONNÉES EMPLACEMENT", font=("TIMES NEW ROMAN", 24),
                                text_color='cyan')
           titre.grid(row=0, column=0, columnspan=2, pady=10, sticky="n")

           # Frame for displaying the table
           self.display_frame = ctk.CTkFrame(self.main_frame, bg_color='gray20', fg_color='gray20', corner_radius=10)
           self.display_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

           self.display_frame.grid_rowconfigure(0, weight=1)
           self.display_frame.grid_columnconfigure(0, weight=1)

           # Frame for the buttons
           self.button_frame = ctk.CTkFrame(self.main_frame, bg_color='gray12', fg_color='gray12')
           self.button_frame.grid(row=1, column=1, padx=10, pady=10, sticky="ns")

           # Buttons placed using pack() inside the button frame
           self.refresh_btn = ctk.CTkButton(self.button_frame, text="Actualiser", command=self.display_data, height=40)
           self.refresh_btn.pack(pady=10)

           self.delete_btn = ctk.CTkButton(self.button_frame, text="Supprimer la donnée", command=self.delete_data,
                                           height=40)
           self.delete_btn.pack(pady=10)

           self.add_btn = ctk.CTkButton(self.button_frame, text="Ajouter une donnée", command=self.open_add_data_window,
                                        height=40)
           self.add_btn.pack(pady=10)

           self.print_btn = ctk.CTkButton(self.button_frame, text="Imprimer", command=self.print_pdf, height=40)
           self.print_btn.pack(pady=10)

           self.pdf_button = ctk.CTkButton(self.button_frame, text="Exporter en PDF", command=self.save_to_pdf)
           self.pdf_button.pack(pady=10)

           self.manage_files_btn = ctk.CTkButton(self.button_frame, text="Gérer les fichiers",
                                                 command=self.open_manage_files_window, height=40)
           self.manage_files_btn.pack(pady=10)

           # Treeview styling
           style = ttk.Style()
           style.theme_use("default")
           style.configure("Treeview",
                           background="#D3D3D3",
                           foreground="black",
                           rowheight=25,
                           fieldbackground="#D3D3D3")
           style.map("Treeview",
                     background=[('selected', '#528B8B')])

           style.configure("Treeview.Heading",
                           font=("TIMES NEW ROMAN", 10, 'bold'),
                           background="gray20",
                           foreground="white",
                           relief="flat")
           style.map("Treeview.Heading",
                     background=[('active', 'gray20')])

           self.emplacement_tree = ttk.Treeview(self.display_frame,
                                                columns=("ID","Total Hectares", "Total Hectares a Exploiter",
                                                         "PH du Secteur", "Produits a Exploiter", "Surface",
                                                         "Kg de semance/hectare", "N* mesure d'angree",
                                                         "RECOLTE ENVISAGEE", "RECOLTE REEL", "Depences effectuer",
                                                         "Detail sur les Depences", "Date"), show="headings")

           self.emplacement_tree.heading("ID", text="ID produit")
           self.emplacement_tree.heading("Total Hectares", text="Total Hectares")
           self.emplacement_tree.heading("Total Hectares a Exploiter", text="Total Hectares à Exploiter")
           self.emplacement_tree.heading("PH du Secteur", text="PH du Secteur")
           self.emplacement_tree.heading("Produits a Exploiter", text="Produits à Exploiter")
           self.emplacement_tree.heading("Surface", text="Surface")
           self.emplacement_tree.heading("Kg de semance/hectare", text="Kg de semence/hectare")
           self.emplacement_tree.heading("N* mesure d'angree", text="N° Mesure d'engrais")
           self.emplacement_tree.heading("RECOLTE ENVISAGEE", text="RÉCOLTE ENVISAGÉE")
           self.emplacement_tree.heading("RECOLTE REEL", text="RÉCOLTE RÉELLE")
           self.emplacement_tree.heading("Depences effectuer", text="Dépenses à effectuer")
           self.emplacement_tree.heading("Detail sur les Depences", text="Détail sur les Dépenses")
           self.emplacement_tree.heading("Date", text="Date")

           self.emplacement_tree.column("ID", width=30)
           self.emplacement_tree.column("Total Hectares", width=100)
           self.emplacement_tree.column("Total Hectares a Exploiter", width=120)
           self.emplacement_tree.column("PH du Secteur", width=80)
           self.emplacement_tree.column("Produits a Exploiter", width=150)
           self.emplacement_tree.column("Surface", width=70)
           self.emplacement_tree.column("Kg de semance/hectare", width=120)
           self.emplacement_tree.column("N* mesure d'angree", width=100)
           self.emplacement_tree.column("RECOLTE ENVISAGEE", width=120)
           self.emplacement_tree.column("RECOLTE REEL", width=120)
           self.emplacement_tree.column("Depences effectuer", width=120)
           self.emplacement_tree.column("Detail sur les Depences", width=200)
           self.emplacement_tree.column("Date", width=100)

           self.emplacement_tree.grid(row=0, column=0, sticky="nsew")
           self.scrollbar_y = ttk.Scrollbar(self.display_frame, orient="vertical", command=self.emplacement_tree.yview)
           self.scrollbar_y.grid(row=0, column=1, sticky="ns")
           self.scrollbar_x = ttk.Scrollbar(self.display_frame, orient="horizontal", command=self.emplacement_tree.xview)
           self.scrollbar_x.grid(row=1, column=0, sticky="ew")
           self.emplacement_tree.configure(yscrollcommand=self.scrollbar_y.set, xscrollcommand=self.scrollbar_x.set)

           # Display data on startup
           self.display_data()

           # Total_Hectares REAL,
           # TotalHectares_a_Exploiter REAL,
           # PH_du_Secteur TEXT,
           # Produits_a_Exploiter TEXT,
           # Surface REAL,
           # Kg_de_semance_hectare REAL,
           # N_mesure_d_angree TEXT,
           # RECOLTE_ENVISAGEE REAL,
           # RECOLTEREEL REAL,
           # Depences_effectuer REAL,
           # Detail_sur_les_Depences TEXT,
           # Date TEXT

       #def init_db(self):
       #    """Initializes the database and creates a test table."""
       #    conn = sqlite3.connect("my_ferme.db")
       #    cursor = conn.cursor()
       #    cursor.execute(""" CREATE TABLE IF NOT EXISTS Emplacement(
       #            id_produit INTEGER PRIMARY KEY AUTOINCREMENT,
       #            Total_Hectares TEXT,
       #            TotalHectares_a_Exploiter TEXT,
       #            PH_du_Secteur TEXT,
       #            Produits_a_Exploiter TEXT,
       #            Surface TEXT,
       #            Kg_de_semance_hectare TEXT,
       #            N_mesure_d_angree TEXT,
       #            RECOLTE_ENVISAGEE TEXT,
       #            RECOLTEREEL TEXT,
       #            Depences_effectuer TEXT,
       #            Detail_sur_les_Depences TEXT,
       #            Date TEXT)""")
       #    conn.commit()
#
       #    # Adding some test data if the table is empty
       #    cursor.execute("SELECT COUNT(*) FROM Emplacement")
       #    count = cursor.fetchone()[0]
       #    if count == 0:
       #        pass
       #        #cursor.execute("""
       #        #    INSERT INTO Emplacement (Total_Hectares, TotalHectares_a_Exploiter, PH_du_Secteur, Produits_a_Exploiter, Surface, Kg_de_semance_hectare, N_mesure_d_angree, RECOLTE_ENVISAGEE, RECOLTEREEL, Depences_effectuer, Detail_sur_les_Depences, Date)
       #        #    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
       #        #""", (10, 5, "6.5", "Maïs", 50, 25, "N-P-K 15-15-15", 1500, 1450, 5000, "Achat de semences et d'engrais",
       #        #      "2023-05-15"))
       #        #cursor.execute("""
       #        #    INSERT INTO Emplacement (Total_Hectares, TotalHectares_a_Exploiter, PH_du_Secteur, Produits_a_Exploiter, Surface, Kg_de_semance_hectare, N_mesure_d_angree, RECOLTE_ENVISAGEE, RECOLTEREEL, Depences_effectuer, Detail_sur_les_Depences, Date)
       #        #    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
       #        #""", (20, 15, "7.0", "Blé", 150, 100, "Urée", 4000, 3800, 8000, "Travail du sol et récolte", "2023-06-20"))
       #        #conn.commit()
#
       #    conn.close()



       def fetch_emplacement(self):
           """Fetches all data from the Emplacement table."""
           conn = sqlite3.connect("my_ferme.db")
           cursor = conn.cursor()
           cursor.execute("SELECT * FROM Emplacement")
           data = cursor.fetchall()
           conn.close()
           #print(data)
           return data


       def display_data(self):
           """Displays fetched data in the Treeview."""
           for item in self.emplacement_tree.get_children():
               self.emplacement_tree.delete(item)
           data = self.fetch_emplacement()
           for row in data:
               self.emplacement_tree.insert("", "end", values=row)

       def delete_data(self):
           """Deletes a selected row from the database and the Treeview."""
           selected_item = self.emplacement_tree.focus()
           if not selected_item:
               messagebox.showerror(title="Erreur", message="Veuillez sélectionner une ligne à supprimer.")
               return

           confirmation = messagebox.askyesno(
               "Confirmation de suppression",
               "Êtes-vous sûr de vouloir supprimer cette ligne ?"
           )

           if confirmation:
               item_values = self.emplacement_tree.item(selected_item, 'values')
               row_id = item_values[0]
               conn = sqlite3.connect("my_ferme.db")
               cursor = conn.cursor()
               cursor.execute("DELETE FROM Emplacement WHERE id_produit = ?", (row_id,))
               conn.commit()
               conn.close()
               self.emplacement_tree.delete(selected_item)
               messagebox.showinfo("Succès", "La ligne a été supprimée avec succès.")

       def open_add_data_window(self):
           def fetch_donnees():
               """Fetches all data from the Emplacement table."""
               conn = sqlite3.connect("my_ferme.db")
               cursor = conn.cursor()
               cursor.execute("SELECT nom_produit FROM Produits")
               datal = cursor.fetchone()
               conn.close()
               print(datal)
               return datal

           """Ouvre une nouvelle fenêtre pour ajouter une nouvelle entrée de données, avec une barre de défilement."""
           add_window = ctk.CTkToplevel(self)
           add_window.title("Ajouter une nouvelle donnée")
           add_window.geometry("500x750+200")
           add_window.resizable(True, True)
           add_window.grab_set()

           # Cadre avec barre de défilement pour contenir les champs de saisie et le bouton
           scrollable_frame = ctk.CTkScrollableFrame(add_window, fg_color="gray12")
           scrollable_frame.pack(fill="both", expand=True, padx=10, pady=10)


           # Labels et champs de saisie pour la nouvelle fenêtre
           labels = ["Total Hectares","nom_produit","Total Hectares a Exploiter", "PH du Secteur", "Surface", "Kg de semance/hectare",
               "N° Mesure d'engrais", "RECOLTE ENVISAGEE", "RECOLTE REELLE",
               "Depenses a effectuer", "Detail sur les Depenses", "Date"
           ]

           #labele = ["Total Hectares","Produits a Exploiter"]

           self.entries = {}
           #self.combobox = {}
           for i, text in enumerate(labels):
               label = ctk.CTkLabel(scrollable_frame, text=text, font=("Arial", 12))
               label.pack(pady=5, padx=1, anchor="w")
               entry = ctk.CTkEntry(scrollable_frame, width=450)
               entry.pack(pady=5, padx=10)
               self.entries[text] = entry
               
               #total_hectares = self.ctk.Combobox(scrollable_frame, values='')
               #total_hectares.pack(pady=5, padx=10)





           # Bouton pour ajouter les données, maintenant placé dans le cadre défilable
           add_button = ctk.CTkButton(scrollable_frame, text="Ajouter", command=lambda: self.add_data(add_window), height=40)
           add_button.pack(pady=20, padx=10)


       def add_data(self, window):
           """Adds new data to the database from the entry fields."""

           total_hectares = self.entries["Total Hectares"].get()
           total_hectares_exploiter = self.entries["Total Hectares a Exploiter"].get()
           ph = self.entries["PH du Secteur"].get()
           produits = self.entries["nom_produit"].get()
           surface = self.entries["Surface"].get()
           semence_kg = self.entries["Kg de semance/hectare"].get()
           mesure_angree = self.entries["N° Mesure d'engrais"].get()
           recolte_envisagee = self.entries["RECOLTE ENVISAGEE"].get()
           recolte_reelle = self.entries["RECOLTE REELLE"].get()
           depenses = self.entries["Depenses a effectuer"].get()
           details_depenses = self.entries["Detail sur les Depenses"].get()
           date = self.entries["Date"].get()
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
           self.display_data()
           window.destroy()

           #except ValueError:
           #    messagebox.showerror("Erreur", "Veuillez entrer des valeurs numériques valides pour les champs de nombres.")
           #except Exception as e:
           #    messagebox.showerror("Erreur", f"Une erreur est survenue lors de l'ajout: {e}")

       def save_to_pdf(self):
           """
           Saves the treeview data to a PDF file by asking the user for a save location.
           """
           headers = [self.emplacement_tree.heading(col)['text'] for col in self.emplacement_tree['columns']]
           data = [list(self.emplacement_tree.item(item)['values']) for item in self.emplacement_tree.get_children()]

           if not data:
               messagebox.showerror(title="Erreur", message="Le tableau est vide, rien à exporter.")
               return

           output_filename = filedialog.asksaveasfilename(
               defaultextension=".pdf",
               filetypes=[("PDF files", "*.pdf")],
               title="Enregistrer le rapport PDF"
           )

           if not output_filename:
               return None

           header_style = ParagraphStyle('HeaderStyle', alignment=1, fontSize=7, fontName='Helvetica-Bold')
           wrapped_headers = [Paragraph(h, header_style) for h in headers]
           table_data = [wrapped_headers] + data

           try:
               doc = SimpleDocTemplate(output_filename, pagesize=landscape(legal))
               style = TableStyle([
                   ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                   ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                   ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                   ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                   ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                   ('FONTSIZE', (0, 0), (-1, -1), 8),
                   ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                   ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                   ('GRID', (0, 0), (-1, -1), 1, colors.black),
                   ('WORDWRAP', (0, 0), (-1, -1), 1),
               ])

               proportional_widths = [0.07, 0.07, 0.08, 0.06, 0.15, 0.06, 0.09, 0.09, 0.10, 0.10, 0.35, 0.10, 0.08]
               doc_width = landscape(legal)[0] - 4 * doc.leftMargin
               col_widths = [width * doc_width for width in proportional_widths]

               t = LongTable(table_data, colWidths=col_widths)
               t.setStyle(style)
               (doc.build([t]))

               messagebox.showinfo(title="Succès", message=f"Tableau exporté avec succès dans '{output_filename}'")
               return output_filename

           except Exception as e:
               messagebox.showerror(title="Erreur", message=f"Une erreur est survenue lors de l'exportation: {e}")
               return None

       def print_pdf(self):
           """Generates the PDF and opens it in the default program for printing."""
           pdf_path = self.save_to_pdf()
           if pdf_path:
               try:
                   if os.name == 'nt':  # For Windows
                       os.startfile(pdf_path, 'print')
                   else:  # For other systems like macOS and Linux
                       subprocess.Popen(['xdg-open', pdf_path])
               except Exception as e:
                   messagebox.showerror(title="Erreur d'impression", message=f"Impossible d'ouvrir le fichier PDF : {e}")

       def open_manage_files_window(self):
           """Opens a new window to manage saved PDF files."""
           manage_window = ctk.CTkToplevel(self)
           manage_window.title("Gérer les fichiers PDF")
           manage_window.geometry("600x400")
           manage_window.grab_set()

           ctk.CTkLabel(manage_window, text="Fichiers PDF enregistrés", font=("Arial", 16, 'bold')).pack(pady=10)

           # Frame for the treeview
           file_frame = ctk.CTkFrame(manage_window)
           file_frame.pack(padx=10, pady=5, fill="both", expand=True)

           # Treeview to list files
           file_tree = ttk.Treeview(file_frame, columns=("Fichier"), show="headings")
           file_tree.heading("Fichier", text="Nom du fichier")
           file_tree.pack(fill="both", expand=True)
           self.populate_file_tree(file_tree)

           # Frame for buttons
           button_frame = ctk.CTkFrame(manage_window)
           button_frame.pack(pady=10)

           open_btn = ctk.CTkButton(button_frame, text="Ouvrir", command=lambda: self.open_file(file_tree))
           open_btn.pack(side="left", padx=5)

           delete_btn = ctk.CTkButton(button_frame, text="Supprimer", command=lambda: self.delete_file(file_tree))
           delete_btn.pack(side="left", padx=5)

           # New button to print the selected file directly
           print_btn = ctk.CTkButton(button_frame, text="Imprimer",
                                     command=lambda: self.print_file_from_manager(file_tree))
           print_btn.pack(side="left", padx=5)

       def populate_file_tree(self, tree):
           """Populates the file treeview with PDF files from the current directory."""
           for item in tree.get_children():
               tree.delete(item)

           pdf_files = [f for f in os.listdir('.') if f.endswith('.pdf')]
           for pdf in pdf_files:
               tree.insert("", "end", values=(pdf,))

       def open_file(self, tree):
           """Opens the selected PDF file."""
           selected_item = tree.focus()
           if not selected_item:
               messagebox.showerror("Erreur", "Veuillez sélectionner un fichier à ouvrir.")
               return

           file_name = tree.item(selected_item, 'values')[0]
           try:
               if os.name == 'nt':  # For Windows
                   os.startfile(file_name)
               else:  # For other systems like macOS and Linux
                   subprocess.Popen(['xdg-open', file_name])
           except Exception as e:
               messagebox.showerror("Erreur d'ouverture", f"Impossible d'ouvrir le fichier : {e}")

       def delete_file(self, tree):
           """Deletes the selected PDF file."""
           selected_item = tree.focus()
           if not selected_item:
               messagebox.showerror("Erreur", "Veuillez sélectionner un fichier à supprimer.")
               return

           file_name = tree.item(selected_item, 'values')[0]
           confirmation = messagebox.askyesno("Confirmation",
                                              f"Êtes-vous sûr de vouloir supprimer le fichier '{file_name}' ?")

           if confirmation:
               try:
                   os.remove(file_name)
                   tree.delete(selected_item)
                   messagebox.showinfo("Succès", "Fichier supprimé avec succès.")
               except Exception as e:
                   messagebox.showerror("Erreur de suppression", f"Impossible de supprimer le fichier : {e}")

       def print_file_from_manager(self, tree):
           """Prints the selected PDF file from the file manager window."""
           selected_item = tree.focus()
           if not selected_item:
               messagebox.showerror("Erreur", "Veuillez sélectionner un fichier à imprimer.")
               return

           file_name = tree.item(selected_item, 'values')[0]
           try:
               if os.name == 'nt':  # For Windows
                   os.startfile(file_name, 'print')
               else:  # For other systems like macOS and Linux
                   # On systems other than Windows, the 'print' verb is not standard
                   subprocess.Popen(['xdg-open', file_name])
                   messagebox.showinfo("Information",
                                       "Le fichier a été ouvert dans votre visionneuse de PDF par défaut. Veuillez utiliser la fonction d'impression de l'application.")
           except Exception as e:
               messagebox.showerror("Erreur d'impression", f"Impossible d'imprimer le fichier : {e}")


   if __name__ == "__main__":
       app = FermeApp()
       app.mainloop()