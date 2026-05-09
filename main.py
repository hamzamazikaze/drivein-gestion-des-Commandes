import tkinter as tk
from tkinter import messagebox


class Commande:
    def __init__(self, n_cmd, details, prix_total):
        self.n_cmd       = n_cmd
        self.details     = details
        self.prix_total  = prix_total
        self.next        = None

    def __str__(self):
        return f"#{self.n_cmd} | {self.details} | {self.prix_total} DH"


class FileAttenteDriveIn:
    def __init__(self):
        self.head = None

    def ajouter_nouvelle_cmd(self, n_cmd, details, prix_total):
        nouvelle_commande = Commande(n_cmd, details, prix_total)
        if self.head is None:
            self.head = nouvelle_commande
            return
        last_commande = self.head
        while last_commande.next:
            last_commande = last_commande.next
        last_commande.next = nouvelle_commande

    def traitement(self):
        if self.head is None:
            raise ValueError("la liste des commandes est vide.")
        servie    = self.head
        self.head = self.head.next
        return servie

    def annuler_cmd(self, n_cmd):
        if self.head is None:
            raise ValueError("la liste des commandes est vide.")
        if self.head.n_cmd == n_cmd:
            self.head = self.head.next
            return
        current = self.head
        while current.next is not None:
            if current.next.n_cmd == n_cmd:
                current.next = current.next.next
                return
            current = current.next
        raise ValueError(f"la commande N '{n_cmd}' n'apparaît pas dans la liste")

    def apercu(self):
        """traverse la liste et retourne une liste de chaînes pour l'affichage"""
        resultat = []
        temp     = self.head
        pos      = 1
        while temp:
            resultat.append(f"{pos}. {temp}")
            temp = temp.next
            pos += 1
        return resultat

    def est_vide(self):
        return self.head is None

    def taille(self):
        count   = 0
        current = self.head
        while current:
            count  += 1
            current = current.next
        return count

class AppDriveIn:
    def __init__(self, root):
        self.root = root
        self.file = FileAttenteDriveIn()
        self.root.title("Gestion des Commandes")
        self.root.resizable(False, False)
        self._construire_ui()
        self._actualiser_affichage()

    def _construire_ui(self):

        tk.Label(self.root, text="gestion des Commandes",
                 font=("Helvetica", 13, "bold")).pack(pady=(10, 6))
        tk.Frame(self.root, height=1, bg="gray").pack(fill="x", padx=10)

        corps = tk.Frame(self.root)
        corps.pack(padx=10, pady=8, fill="both", expand=True)

        gauche = tk.Frame(corps)
        gauche.pack(side="left", fill="y", padx=(0, 10))

        cadre1 = tk.LabelFrame(gauche, text="Nouvelle Commande", padx=8, pady=8)
        cadre1.pack(fill="x", pady=(0, 8))

        tk.Label(cadre1, text="Numéro de commande :").grid(row=0, column=0, sticky="w")
        self.entry_numero = tk.Entry(cadre1, width=20)
        self.entry_numero.grid(row=0, column=1, pady=3)
        self.entry_numero.focus()

        tk.Label(cadre1, text="Détails :").grid(row=1, column=0, sticky="w")
        self.entry_details = tk.Entry(cadre1, width=20)
        self.entry_details.grid(row=1, column=1, pady=3)

        tk.Label(cadre1, text="Prix (DH) :").grid(row=2, column=0, sticky="w")
        self.entry_prix = tk.Entry(cadre1, width=20)
        self.entry_prix.grid(row=2, column=1, pady=3)

        tk.Button(cadre1, text="Ajouter à la file",
                  width=22, command=self._ajouter).grid(row=3, column=0,
                  columnspan=2, pady=(8, 0))

        cadre2 = tk.LabelFrame(gauche, text="Traitement", padx=8, pady=8)
        cadre2.pack(fill="x", pady=(0, 8))
        tk.Button(cadre2, text="Servir la prochaine commande",
                  width=28, command=self._servir).pack()

        cadre3 = tk.LabelFrame(gauche, text="Annulation", padx=8, pady=8)
        cadre3.pack(fill="x")

        tk.Label(cadre3, text="Numéro à annuler :").grid(row=0, column=0, sticky="w")
        self.entry_annuler = tk.Entry(cadre3, width=20)
        self.entry_annuler.grid(row=0, column=1, pady=3)
        tk.Button(cadre3, text="Annuler cette commande",
                  width=22, command=self._annuler).grid(row=1, column=0,
                  columnspan=2, pady=(8, 0))

        droite = tk.LabelFrame(corps, text="File d'attente (Temps Réel)", padx=8, pady=8)
        droite.pack(side="left", fill="both", expand=True)

        self.label_compteur = tk.Label(droite, text="En attente : 0 commande(s)",
                                       font=("Helvetica", 10, "bold"))
        self.label_compteur.pack(anchor="w", pady=(0, 6))

        scrollbar = tk.Scrollbar(droite)
        scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(droite, width=42, height=16,
                                  yscrollcommand=scrollbar.set,
                                  font=("Courier", 10))
        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.listbox.yview)


    def _ajouter(self):
        numero  = self.entry_numero.get().strip()
        details = self.entry_details.get().strip()
        prix    = self.entry_prix.get().strip()

        if not numero or not details or not prix:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs.")
            return
        try:
            float(prix)
        except ValueError:
            messagebox.showerror("Erreur", "Le prix doit être un nombre")
            return

        self.file.ajouter_nouvelle_cmd(numero, details, prix)

        self.entry_numero.delete(0, tk.END)
        self.entry_details.delete(0, tk.END)
        self.entry_prix.delete(0, tk.END)
        self.entry_numero.focus()
        self._actualiser_affichage()

    def _servir(self):
        try:
            servie = self.file.traitement()
            messagebox.showinfo("Commande servie",
                                f"La commande N {servie.n_cmd} a ete traitee avec succes ")
            self._actualiser_affichage()
        except ValueError as e:
            messagebox.showerror("Erreur", str(e))

    def _annuler(self):
        numero = self.entry_annuler.get().strip()
        if not numero:
            messagebox.showerror("Erreur", "Saisissez un numero de commande.")
            return
        try:
            self.file.annuler_cmd(numero)
            messagebox.showinfo("Commande annulee",
                                f"La commande N '{numero}' a été annulée.")
            self.entry_annuler.delete(0, tk.END)
            self._actualiser_affichage()
        except ValueError as e:
            messagebox.showerror("Erreur", str(e))

    def _actualiser_affichage(self):
        self.listbox.delete(0, tk.END)
        if self.file.est_vide():
            self.listbox.insert(tk.END, "— File vide —")
        else:
            for ligne in self.file.apercu():
                self.listbox.insert(tk.END, f"  {ligne}")
        self.label_compteur.config(
            text=f"En attente : {self.file.taille()} commande(s)")


if __name__ == "__main__":
    root = tk.Tk()
    AppDriveIn(root)
    root.mainloop()