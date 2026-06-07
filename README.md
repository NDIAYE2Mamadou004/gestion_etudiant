# 📚 Gestion des Étudiants — Python + SQLite

Application CLI simple et modulaire pour gérer des étudiants, leurs matières et leurs notes.  
Calcul automatique des moyennes pondérées avec génération de relevés.

---

## 🗂️ Architecture (séparation des niveaux)

| Fichier | Rôle |
|---------|------|
| `models.py` | Classes de données (`Etudiant`, `Matiere`, `Note`) + validation |
| `database.py` | Connexion SQLite, création des tables |
| `services.py` | **Logique métier** : CRUD, recherche, calcul des moyennes |
| `main.py` | **Interface CLI** : menus interactifs, affichage |

> Aucun framework externe requis — 100 % Python standard.

---

## 🚀 Lancement

```bash
cd gestion_etudiants
python main.py
```

---

## ⚡ Fonctionnalités

- **Étudiants** : Ajout, liste, recherche (ID/nom), modification, suppression
- **Matières** : Création avec coefficient
- **Notes** : Attribution par étudiant/matière (0–20)
- **Moyennes** : Calcul pondéré automatique + mention
- **Relevé** : Vue complète étudiant + notes + moyenne
- **Validation** : Email, âge, notes, coefficients vérifiés

---

## 🗃️ Schéma de la base SQLite

```
etudiants(id, nom, prenom, age, classe, email)
matieres(id, nom, coefficient)
notes(id, etudiant_id, matiere_id, valeur)
```

---

## 📌 Exemple d'utilisation rapide

1. Lancer `python main.py`
2. Choisir **1** → Ajouter un étudiant (ex: DUPONT, Jean, 20, L2, jean@mail.com)
3. Choisir **6** → Ajouter une matière (ex: PYTHON, coef 3)
4. Choisir **7** → Ajouter une note (ID étudiant, ID matière, 15.5)
5. Choisir **8** → Voir le relevé complet

---

## 🔮 Extensions possibles

- Export PDF du relevé (avec `reportlab`)
- Interface graphique Tkinter
- Import CSV d'étudiants
- Statistiques de classe

---

**Auteur** : Mamadou Ndiaye — L2 IAGE
