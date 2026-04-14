import random

def generer_isbn() -> str:
    return ''.join(str(random.randint(0, 9)) for _ in range(13))

def valider_donnees_livre(titre: str, auteur: str):
    if not titre.strip():
        raise ValueError("Le titre ne peut pas être vide.")
    if not auteur.strip():
        raise ValueError("L'auteur ne peut pas être vide.")
