class Panier:
    def __init__(self, client):
        self.client = client
        self.lignes_panier = []


    class LigneArticle:
        def __init__(self, nomArti, prixUn, qteCh):
            self.nomArti = nomArti
            self.prixUn = prixUn
            self.qteCh = qteCh
            
        def Sous_total(self):
            return self.prixUn * self.qteCh
        
        
    def add_Arti(self, nom_Art, prix_Art, qte_Art):
        newLigne = self.LigneArticle(nom_Art, prix_Art, qte_Art)
        self.LigneArticle.append(newLigne)


    def Mont_total(self):
        montantT = 0
        for ligne in self.lignes_panier:
            montantT += ligne.Sous_total
        return montantT  

    
    def Recap(self):
        print("---PANIER CLIENT :  {self.client} ---")
        for ligne in self.lignes_panier:
            print("{ligne.nomArti}:\n Prix Unitaire: {ligne.prixUn}\n Quantité: {ligne.qteCh}")
            print("Prix Total: {ligne.Sous_total()}\n Total à payer : {ligne.montantT}")