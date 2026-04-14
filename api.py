from fastapi import FastAPI, HTTPException, status
from typing import List

import schemas
from services import GestionBibliothequeService

app = FastAPI(title="Gestion Bibliothèque API")

@app.post("/livres/", response_model=schemas.LivreResponse, status_code=status.HTTP_201_CREATED)
def ajouter_livre(livre: schemas.LivreCreate):
    try:
        nouveau_livre = GestionBibliothequeService.addLivre(livre.titre, livre.auteur)
        return nouveau_livre
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/livres/{isbn}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_livre(isbn: str):
    try:
        GestionBibliothequeService.removeLivre(isbn)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.post("/livres/{isbn}/emprunter", response_model=schemas.LivreResponse)
def emprunter_livre(isbn: str):
    try:
        livre = GestionBibliothequeService.empruntLivre(isbn)
        return livre
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/livres/{isbn}/rendre", response_model=schemas.LivreResponse)
def rendre_livre(isbn: str):
    try:
        livre = GestionBibliothequeService.rendreLivre(isbn)
        return livre
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/livres/", response_model=List[schemas.LivreResponse])
def lister_tous_les_livres():
    return GestionBibliothequeService.showAllLivres()

@app.get("/livres/disponibles", response_model=List[schemas.LivreResponse])
def lister_livres_disponibles():
    return GestionBibliothequeService.showLivresDispo()

@app.get("/livres/recherche/", response_model=List[schemas.LivreResponse])
def rechercher_livre(q: str):
    try:
        resultats = GestionBibliothequeService.searchLivre(q)
        return resultats
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
