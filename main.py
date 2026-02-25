from file1 import professeur

p1=professeur("mouhamed","yazid","0555555555","informatique","sidi bel abbes","celibataire","01/01/1980","mouhamed@email.com",15000)
p2=professeur("abdelhadi"," essalhi", "000000000","math","soq sebt","marie","15/05/1975","abdelhadi@email.com",15000)
p3=professeur("kamal", "moufal","111111111","physique","sidi boughaleb","marie","20/03/1985","kamal@email.com",15000)

anc1=input(f"entrer l'ancienneté du professeur  {p1.nom} : ")
anc2=input(f"entrer l'ancienneté du professeur  {p2.nom} : ")
anc3=input(f"entrer l'ancienneté du professeur  {p3.nom} : ")

p1.anciennete=int(anc1)
p2.anciennete=int(anc2) 
p3.anciennete=int(anc3)

print(f"le salaire du professeur {p1.nom} est : {p1.nom:} {p1.calculsalairetotal()} DH")
print(f"le salaire du professeur {p2.nom} est : {p2.nom:} {p2.calculsalairetotal()} DH")
print(f"le salaire du professeur {p3.nom} est : {p3.nom:} {p3.calculsalairetotal()} DH")

p1.enregistrer()
p2.enregistrer()
p3.enregistrer()