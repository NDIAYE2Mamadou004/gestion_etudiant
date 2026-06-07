"""
Gestion de la base de données SQLite.
"""
import sqlite3
from typing import Optional

DB_NAME = "etudiants.db"


def get_connection() -> sqlite3.Connection:
    """Retourne une connexion à la base de données."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Pour accéder aux colonnes par nom
    return conn


def init_database() -> None:
    """Crée les tables si elles n'existent pas."""
    conn = get_connection()
    cursor = conn.cursor()

    # Table étudiants
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS etudiants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            prenom TEXT NOT NULL,
            age INTEGER NOT NULL CHECK(age > 0 AND age < 150),
            classe TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    # Table matières
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matieres (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL UNIQUE,
            coefficient REAL NOT NULL CHECK(coefficient > 0)
        )
    """)

    # Table notes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            etudiant_id INTEGER NOT NULL,
            matiere_id INTEGER NOT NULL,
            valeur REAL NOT NULL CHECK(valeur >= 0 AND valeur <= 20),
            FOREIGN KEY (etudiant_id) REFERENCES etudiants(id) ON DELETE CASCADE,
            FOREIGN KEY (matiere_id) REFERENCES matieres(id) ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()
    print("✅ Base de données initialisée.")
