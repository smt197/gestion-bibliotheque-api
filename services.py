import storage
import validation

class GestionBibliothequeService:
    @staticmethod
    def addLivre(titre: str, auteur: str):
        validation.valider_donnees_livre(titre, auteur)
        
        # Vérification des doublons de titre (Optionnel mais présent dans l'ancien code)
        tous_les_livres = storage.obtenir_tous_les_livres()
        for liv in tous_les_livres:
            if liv["titre"].lower() == titre.lower():
                raise ValueError("Ce livre existe déjà !")
                
        isbn = validation.generer_isbn()
        return storage.ajouter_livre(isbn, titre, auteur)

    @staticmethod
    def removeLivre(isbn: str):
        if not storage.supprimer_livre(isbn):
            raise ValueError("Livre introuvable ou numéro invalide.")
        return True

    @staticmethod
    def empruntLivre(isbn: str):
        livre = storage.obtenir_livre_par_isbn(isbn)
        if not livre:
            raise ValueError("Le livre avec cet ISBN n'existe pas.")
            
        if not livre["disponible"]:
            raise ValueError("Le livre n'est pas disponible.")
            
        storage.modifier_disponibilite(isbn, False)
        return storage.obtenir_livre_par_isbn(isbn)

    @staticmethod
    def rendreLivre(isbn: str):
        livre = storage.obtenir_livre_par_isbn(isbn)
        if not livre:
            raise ValueError("Le livre avec cet ISBN n'existe pas.")
            
        if livre["disponible"]:
            raise ValueError("Ce livre est déjà disponible/rendu.")
            
        storage.modifier_disponibilite(isbn, True)
        return storage.obtenir_livre_par_isbn(isbn)

    @staticmethod
    def showAllLivres():
        return storage.obtenir_tous_les_livres()

    @staticmethod
    def showLivresDispo():
        return storage.obtenir_livres_disponibles()

    @staticmethod
    def searchLivre(mot_cle: str):
        if not mot_cle.strip():
            raise ValueError("Le mot-clé de recherche ne peut pas être vide.")
        return storage.rechercher_livre(mot_cle)
