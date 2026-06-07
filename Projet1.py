class Etudiant:
    def __init__(self, nom):
        self.nom = nom
        self.note = [] 
    def add_note(self,note):
        self.note.append(note)
    def moy_id(self):
        somme = 0
        nbTotal = 0
        for note in self.note:
            somme += note
            nbTotal += 1
        return somme / nbTotal
    


class Filiere:
    def __init__(self, fNom):
        self.fNom = fNom
        self.etudiant = []
    def inscri_ption(self, nouveau):
        self.fNom.append(nouveau)
    def  moy_gene(self):
        sommeGene = 0
        for etudiant in self.etudiant:
            sommeGene += sommeGene + etudiant.moy_id()
            return sommeGene / len(self.etudiant)
        