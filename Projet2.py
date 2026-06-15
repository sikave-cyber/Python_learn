class Panier:
    def __init__(self, client):
        self.client = client
        self.lignes_panier = []


    class LigneArticle:
        def __init__(self, nomarti, prixun, qtech):
            self.nomarti = nomarti
            self.prixun = prixun
            self.qtech = qtech
            
        def Sous_total(self):
            return self.prixun * self.qtech
        
        
    def add_Arti(self, nom_art, prix_art, qte_art):
        newLigne = self.LigneArticle(nom_art, prix_art, qte_art)
        self.lignes_panier.append(newLigne)


    def mont_total(self):
        montantT = 0
        for ligne in self.lignes_panier:
            montantT += ligne.Sous_total()
        return montantT  

    
    def recap(self):
        print(f"---PANIER CLIENT--- :  {self.client} ")
        for ligne in self.lignes_panier:
            print(f"{ligne.nomarti}:\n Prix Unitaire: {ligne.prixun}FCFA\n")
            print(f"Quantité: {ligne.qtech}\n Prix Total: {ligne.Sous_total()}FCFA\n")
        print(f"Total à payer : {self.mont_total()} FCFA")