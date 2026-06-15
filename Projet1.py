class Etudiant:
    def __init__(self, nom):
        self.nom = nom
        self.note = [] 
    def add_note(self,note):
        self.note.append(note)
    def moy_id(self):
        if len(self.note) == 0:
            return 0
        somme = 0
        nbTotal = 0
        for note in self.note:
            somme += note
            nbTotal += 1
        return somme / nbTotal
    


class Filiere:
    def __init__(self, fnom):
        self.fnom = fnom
        self.etudiant = []
    def inscri_ption(self, nouveau):
        self.etudiant.append(nouveau)
    def  moy_gene(self):
        if len(self.etudiant) == 0:
            return 0
        sommegene = 0
        for etudiant in self.etudiant:
            sommegene += etudiant.moy_id()
        return sommegene / len(self.etudiant)
        