"""
Logique métier : CRUD étudiants, notes, calcul des moyennes.
"""
from typing import List, Optional, Dict
from database import get_connection
from models import Etudiant, Matiere, Note


# ─── ÉTUDIANTS ───

def ajouter_etudiant(etudiant: Etudiant) -> int:
    """Ajoute un étudiant et retourne son ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO etudiants (nom, prenom, age, classe, email) VALUES (?, ?, ?, ?, ?)",
        (etudiant.nom, etudiant.prenom, etudiant.age, etudiant.classe, etudiant.email)
    )
    conn.commit()
    etudiant_id = cursor.lastrowid
    conn.close()
    return etudiant_id


def lister_etudiants() -> List[Dict]:
    """Retourne la liste de tous les étudiants."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM etudiants ORDER BY nom, prenom")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def rechercher_etudiant_par_id(etudiant_id: int) -> Optional[Dict]:
    """Recherche un étudiant par son ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM etudiants WHERE id = ?", (etudiant_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def rechercher_etudiants_par_nom(nom: str) -> List[Dict]:
    """Recherche des étudiants par nom (partiel)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM etudiants WHERE nom LIKE ? OR prenom LIKE ? ORDER BY nom",
        (f"%{nom}%", f"%{nom}%")
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def modifier_etudiant(etudiant_id: int, etudiant: Etudiant) -> bool:
    """Modifie un étudiant existant."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE etudiants SET nom=?, prenom=?, age=?, classe=?, email=? WHERE id=?",
        (etudiant.nom, etudiant.prenom, etudiant.age, etudiant.classe, etudiant.email, etudiant_id)
    )
    conn.commit()
    modified = cursor.rowcount > 0
    conn.close()
    return modified


def supprimer_etudiant(etudiant_id: int) -> bool:
    """Supprime un étudiant et ses notes (CASCADE)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM etudiants WHERE id = ?", (etudiant_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted


# ─── MATIÈRES ───

def ajouter_matiere(matiere: Matiere) -> int:
    """Ajoute une matière et retourne son ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO matieres (nom, coefficient) VALUES (?, ?)",
        (matiere.nom, matiere.coefficient)
    )
    conn.commit()
    matiere_id = cursor.lastrowid
    conn.close()
    return matiere_id


def lister_matieres() -> List[Dict]:
    """Retourne la liste de toutes les matières."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM matieres ORDER BY nom")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


# ─── NOTES ───

def ajouter_note(note: Note) -> int:
    """Ajoute une note et retourne son ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO notes (etudiant_id, matiere_id, valeur) VALUES (?, ?, ?)",
        (note.etudiant_id, note.matiere_id, note.valeur)
    )
    conn.commit()
    note_id = cursor.lastrowid
    conn.close()
    return note_id


def lister_notes_etudiant(etudiant_id: int) -> List[Dict]:
    """Retourne toutes les notes d'un étudiant avec le nom de la matière."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT n.id, m.nom as matiere, m.coefficient, n.valeur
        FROM notes n
        JOIN matieres m ON n.matiere_id = m.id
        WHERE n.etudiant_id = ?
        ORDER BY m.nom
    """, (etudiant_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


# ─── MOYENNES ───

def calculer_moyenne_etudiant(etudiant_id: int) -> Optional[float]:
    """Calcule la moyenne pondérée d'un étudiant."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT SUM(n.valeur * m.coefficient) as total_points,
               SUM(m.coefficient) as total_coeff
        FROM notes n
        JOIN matieres m ON n.matiere_id = m.id
        WHERE n.etudiant_id = ?
    """, (etudiant_id,))
    row = cursor.fetchone()
    conn.close()

    if row and row["total_coeff"] and row["total_coeff"] > 0:
        return round(row["total_points"] / row["total_coeff"], 2)
    return None


def generer_releve(etudiant_id: int) -> Optional[Dict]:
    """Génère un relevé complet : infos étudiant + notes + moyenne."""
    etudiant = rechercher_etudiant_par_id(etudiant_id)
    if not etudiant:
        return None

    notes = lister_notes_etudiant(etudiant_id)
    moyenne = calculer_moyenne_etudiant(etudiant_id)

    return {
        "etudiant": etudiant,
        "notes": notes,
        "moyenne": moyenne,
        "mention": _get_mention(moyenne)
    }


def _get_mention(moyenne: Optional[float]) -> str:
    """Retourne la mention selon la moyenne."""
    if moyenne is None:
        return "Aucune note"
    if moyenne >= 16:
        return "Très Bien"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez Bien"
    if moyenne >= 10:
        return "Passable"
    return "Insuffisant"
