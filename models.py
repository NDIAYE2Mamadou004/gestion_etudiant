"""
Modèles de données pour la gestion des étudiants.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Etudiant:
    """Représente un étudiant."""
    id: Optional[int]
    nom: str
    prenom: str
    age: int
    classe: str
    email: str

    def __post_init__(self):
        if self.age < 0 or self.age > 120:
            raise ValueError("L'âge doit être entre 0 et 120")
        if "@" not in self.email:
            raise ValueError("Email invalide")


@dataclass
class Matiere:
    """Représente une matière."""
    id: Optional[int]
    nom: str
    coefficient: float

    def __post_init__(self):
        if self.coefficient <= 0:
            raise ValueError("Le coefficient doit être positif")


@dataclass
class Note:
    """Représente une note."""
    id: Optional[int]
    etudiant_id: int
    matiere_id: int
    valeur: float

    def __post_init__(self):
        if not 0 <= self.valeur <= 20:
            raise ValueError("La note doit être entre 0 et 20")
