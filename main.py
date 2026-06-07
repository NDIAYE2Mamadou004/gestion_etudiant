"""
Interface CLI interactive pour la gestion des étudiants.
Lancez : python main.py
"""
import os
import sys

from database import init_database
from models import Etudiant, Matiere, Note
from services import (
    ajouter_etudiant, lister_etudiants, rechercher_etudiant_par_id,
    rechercher_etudiants_par_nom, modifier_etudiant, supprimer_etudiant,
    ajouter_matiere, lister_matieres, ajouter_note,
    lister_notes_etudiant, generer_releve, calculer_moyenne_etudiant
)


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nAppuyez sur Entrée pour continuer...")


def menu_principal():
    return """
╔══════════════════════════════════════════╗
║     GESTION DES ÉTUDIANTS - Python     ║
╠══════════════════════════════════════════╣
║  1. Ajouter un étudiant                ║
║  2. Lister tous les étudiants          ║
║  3. Rechercher un étudiant             ║
║  4. Modifier un étudiant               ║
║  5. Supprimer un étudiant              ║
║  6. Gérer les matières                 ║
║  7. Ajouter une note                   ║
║  8. Voir les notes / Relevé            ║
║  9. Calculer la moyenne                ║
║  0. Quitter                            ║
╚══════════════════════════════════════════╝
>>> Votre choix : """


def saisir_etudiant() -> Etudiant:
    print("\n--- Nouvel étudiant ---")
    nom = input("Nom : ").strip().upper()
    prenom = input("Prénom : ").strip().capitalize()
    while True:
        try:
            age = int(input("Âge : "))
            break
        except ValueError:
            print("❌ Veuillez entrer un nombre.")
    classe = input("Classe : ").strip().upper()
    email = input("Email : ").strip().lower()
    return Etudiant(None, nom, prenom, age, classe, email)


def afficher_etudiant(e: dict):
    print(f"  ID: {e['id']} | {e['prenom']} {e['nom']} | {e['age']} ans | {e['classe']} | {e['email']}")


def main():
    init_database()

    while True:
        clear()
        choix = input(menu_principal()).strip()

        # ── 1. Ajouter ──
        if choix == "1":
            try:
                et = saisir_etudiant()
                eid = ajouter_etudiant(et)
                print(f"✅ Étudiant ajouté avec l'ID {eid}")
            except Exception as e:
                print(f"❌ Erreur : {e}")
            pause()

        # ── 2. Lister ──
        elif choix == "2":
            etudiants = lister_etudiants()
            if not etudiants:
                print("\n📭 Aucun étudiant enregistré.")
            else:
                print(f"\n📋 {len(etudiants)} étudiant(s) trouvé(s) :\n")
                for e in etudiants:
                    afficher_etudiant(e)
            pause()

        # ── 3. Rechercher ──
        elif choix == "3":
            print("\n1. Par ID")
            print("2. Par nom/prénom")
            sub = input(">>> ").strip()
            if sub == "1":
                try:
                    eid = int(input("ID : "))
                    e = rechercher_etudiant_par_id(eid)
                    if e:
                        print("\n✅ Étudiant trouvé :")
                        afficher_etudiant(e)
                    else:
                        print("❌ Aucun étudiant avec cet ID.")
                except ValueError:
                    print("❌ ID invalide.")
            elif sub == "2":
                term = input("Nom ou prénom : ").strip()
                results = rechercher_etudiants_par_nom(term)
                if results:
                    print(f"\n✅ {len(results)} résultat(s) :")
                    for e in results:
                        afficher_etudiant(e)
                else:
                    print("❌ Aucun résultat.")
            pause()

        # ── 4. Modifier ──
        elif choix == "4":
            try:
                eid = int(input("ID de l'étudiant à modifier : "))
                e = rechercher_etudiant_par_id(eid)
                if not e:
                    print("❌ Étudiant non trouvé.")
                    pause()
                    continue
                print(f"\nÉtudiant actuel : {e['prenom']} {e['nom']}")
                print("(Laissez vide pour garder la valeur actuelle)")

                nom = input(f"Nom [{e['nom']}] : ").strip().upper() or e['nom']
                prenom = input(f"Prénom [{e['prenom']}] : ").strip().capitalize() or e['prenom']
                age_str = input(f"Âge [{e['age']}] : ").strip()
                age = int(age_str) if age_str else e['age']
                classe = input(f"Classe [{e['classe']}] : ").strip().upper() or e['classe']
                email = input(f"Email [{e['email']}] : ").strip().lower() or e['email']

                updated = Etudiant(None, nom, prenom, age, classe, email)
                if modifier_etudiant(eid, updated):
                    print("✅ Étudiant modifié avec succès.")
                else:
                    print("❌ Erreur lors de la modification.")
            except Exception as e:
                print(f"❌ Erreur : {e}")
            pause()

        # ── 5. Supprimer ──
        elif choix == "5":
            try:
                eid = int(input("ID de l'étudiant à supprimer : "))
                e = rechercher_etudiant_par_id(eid)
                if not e:
                    print("❌ Étudiant non trouvé.")
                    pause()
                    continue
                confirm = input(f"Supprimer {e['prenom']} {e['nom']} ? (o/n) : ").lower()
                if confirm == "o":
                    if supprimer_etudiant(eid):
                        print("✅ Étudiant supprimé.")
                    else:
                        print("❌ Erreur.")
                else:
                    print("Annulé.")
            except ValueError:
                print("❌ ID invalide.")
            pause()

        # ── 6. Matières ──
        elif choix == "6":
            print("\n1. Ajouter une matière")
            print("2. Lister les matières")
            sub = input(">>> ").strip()
            if sub == "1":
                try:
                    nom = input("Nom de la matière : ").strip().upper()
                    coef = float(input("Coefficient : "))
                    mid = ajouter_matiere(Matiere(None, nom, coef))
                    print(f"✅ Matière ajoutée (ID {mid})")
                except Exception as e:
                    print(f"❌ Erreur : {e}")
            elif sub == "2":
                matieres = lister_matieres()
                if matieres:
                    print("\n📚 Matières :")
                    for m in matieres:
                        print(f"  ID {m['id']} | {m['nom']} (coef {m['coefficient']})")
                else:
                    print("📭 Aucune matière.")
            pause()

        # ── 7. Ajouter note ──
        elif choix == "7":
            try:
                eid = int(input("ID étudiant : "))
                if not rechercher_etudiant_par_id(eid):
                    print("❌ Étudiant non trouvé.")
                    pause()
                    continue
                mid = int(input("ID matière : "))
                valeur = float(input("Note (0-20) : "))
                nid = ajouter_note(Note(None, eid, mid, valeur))
                print(f"✅ Note ajoutée (ID {nid})")
            except Exception as e:
                print(f"❌ Erreur : {e}")
            pause()

        # ── 8. Relevé ──
        elif choix == "8":
            try:
                eid = int(input("ID étudiant : "))
                releve = generer_releve(eid)
                if not releve:
                    print("❌ Étudiant non trouvé.")
                    pause()
                    continue

                e = releve["etudiant"]
                print(f"\n{'='*40}")
                print(f"  RELEVÉ DE NOTES")
                print(f"{'='*40}")
                print(f"  {e['prenom']} {e['nom']} | {e['classe']}")
                print(f"{'-'*40}")

                if releve["notes"]:
                    for n in releve["notes"]:
                        print(f"  {n['matiere']:20} ({n['coefficient']}) : {n['valeur']}/20")
                else:
                    print("  Aucune note enregistrée.")

                print(f"{'-'*40}")
                print(f"  MOYENNE : {releve['moyenne']}/20" if releve["moyenne"] else "  MOYENNE : —")
                print(f"  MENTION : {releve['mention']}")
                print(f"{'='*40}")
            except Exception as e:
                print(f"❌ Erreur : {e}")
            pause()

        # ── 9. Moyenne rapide ──
        elif choix == "9":
            try:
                eid = int(input("ID étudiant : "))
                moy = calculer_moyenne_etudiant(eid)
                if moy is not None:
                    print(f"\n📊 Moyenne : {moy}/20")
                else:
                    print("\n📭 Aucune note pour cet étudiant.")
            except Exception as e:
                print(f"❌ Erreur : {e}")
            pause()

        # ── 0. Quitter ──
        elif choix == "0":
            print("\n👋 Au revoir !")
            sys.exit(0)

        else:
            print("❌ Choix invalide.")
            pause()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Interrompu. Au revoir !")
