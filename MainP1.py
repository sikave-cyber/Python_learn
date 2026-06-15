from Projet1 import Etudiant, Filiere

etu1 = Etudiant("Sika")
etu1.add_note(20)
etu1.add_note(11)
etu1.add_note(14)

etu2 = Etudiant("Adam")
etu2.add_note(11)
etu2.add_note(6)
etu2.add_note(19)

etu3 = Etudiant("Eva")
etu3.add_note(13)
etu3.add_note(17)

etu4 = Etudiant("Max")

fil = Filiere("Informatique")
fil.inscri_ption(etu1)
fil.inscri_ption(etu3)
fil.inscri_ption(etu4)

print("Filière : ", fil.fnom)
print("Moyenne de ", etu1.nom, ":", etu1.moy_id())
print("Moyenne de ", etu2.nom, ":", etu2.moy_id())
print("Moyenne de ", etu3.nom, ":", etu3.moy_id())
print("Moyenne de ", etu4.nom, ":", etu4.moy_id())

print("Moyenne générale : ", fil.moy_gene())
