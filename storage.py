import json
import os
from schemas import LivreResponse

DATA_FILE = "livres.json"

def charger_livres():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def sauvegarder_livres(livres):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(livres, f, indent=4, ensure_ascii=False)

def ajouter_livre(isbn: str, titre: str, auteur: str) -> dict:
    livres = charger_livres()
    nouveau_livre = {
        "isbn": isbn,
        "titre": titre,
        "auteur": auteur,
        "disponible": True
    }
    livres.append(nouveau_livre)
    sauvegarder_livres(livres)
    return nouveau_livre

def obtenir_tous_les_livres():
    return charger_livres()

def obtenir_livres_disponibles():
    livres = charger_livres()
    return [l for l in livres if l.get("disponible", False)]

def obtenir_livre_par_isbn(isbn: str):
    livres = charger_livres()
    for l in livres:
        if l["isbn"] == isbn:
            return l
    return None

def supprimer_livre(isbn: str) -> bool:
    livres = charger_livres()
    livres_restants = [l for l in livres if l["isbn"] != isbn]
    if len(livres) == len(livres_restants):
        return False
    sauvegarder_livres(livres_restants)
    return True

def modifier_disponibilite(isbn: str, disponible: bool) -> bool:
    livres = charger_livres()
    for l in livres:
        if l["isbn"] == isbn:
            l["disponible"] = disponible
            sauvegarder_livres(livres)
            return True
    return False

def rechercher_livre(recherche: str):
    livres = charger_livres()
    recherche = recherche.lower()
    resultats = []
    for c in livres:
        if recherche in c["titre"].lower() or recherche in c["auteur"].lower():
            resultats.append(c)
    return resultats
