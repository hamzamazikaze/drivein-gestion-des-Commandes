# Drive-In — Gestion des Commandes

Application de bureau Python pour la gestion des commandes d'un Drive-In.  
Architecture **Modèle-Vue** : Backend liste chaînée / Frontend Tkinter.

---

## Prérequis

- Python 3.x  
- Tkinter (inclus par défaut avec Python, aucune installation requise)

---

## Lancement

```bash
python drive_in_tkinter.py
```

---

## Structure du projet

```
drive_in_tkinter.py   ← code source complet
README.md             ← ce fichier
```

---

## Architecture

### Backend — Liste Chaînée

#### Classe `Commande`
Représente un nœud de la liste chaînée.

| Attribut | Description |
|----------|-------------|
| `n_cmd` | Numéro de la commande |
| `details` | Détails des articles commandés |
| `prix_total` | Prix total en DH |
| `next` | Pointeur vers la commande suivante |

#### Classe `FileAttenteDriveIn`
Gère la file d'attente FIFO via une liste chaînée.

| Méthode | Description |
|---------|-------------|
| `ajouter_nouvelle_cmd(n_cmd, details, prix_total)` | Insère une commande en fin de file |
| `traitement()` | Retire et retourne la commande en tête (FIFO) |
| `annuler_cmd(n_cmd)` | Supprime une commande par son numéro |
| `apercu()` | Parcourt la liste et retourne les lignes d'affichage |
| `est_vide()` | Retourne True si la file est vide |
| `taille()` | Retourne le nombre de commandes en attente |

> Aucune liste Python [] n'est utilisée pour stocker les données.

---

### Frontend — Tkinter

#### Classe `AppDriveIn`

Interface graphique composée de 4 zones :

| Zone | Composants |
|------|------------|
| **Nouvelle Commande** | 3 champs Entry (numéro, détails, prix) + bouton Ajouter |
| **Traitement** | Bouton "Servir la prochaine commande" |
| **Annulation** | Champ Entry (numéro) + bouton Annuler |
| **File d'attente** | Listbox + Label compteur (mise à jour temps réel) |

---

## Fonctionnalités

- **Ajouter** une commande — insérée en fin de file
- **Servir** la prochaine commande — retrait de la tête (FIFO)
- **Annuler** une commande par numéro — suppression par parcours
- **Affichage** automatique après chaque action

---

## Gestion des erreurs

| Situation | Message |
|-----------|---------|
| Champs vides lors d'un ajout | "Veuillez remplir tous les champs." |
| Prix non numérique | "Le prix doit être un nombre." |
| Servir avec file vide | "La liste des commandes est vide." |
| Annuler numéro inexistant | "La commande N° 'X' n'apparait pas dans la liste." |

---

## Exemple d'utilisation

```
Ajouter :  01 | Menu Burger | 45.50 DH
Ajouter :  02  | Menu Pizza, Fanta | 50.50 DH
Ajouter :  03 | Menu Tacos, Frites | 42.50 DH

Servir  ->  La commande N 01 a ete traitee avec succes
Annuler ->  02  ->  La commande N 02 a ete annulee

File restante :
  1. #03 | Menu Tacos, Frites| 42.50 DH
```

---

## Auteur

Projet realise dans le cadre du cours **Structures de Donnees**  
Ecole Superieure de Technologie de Nador
