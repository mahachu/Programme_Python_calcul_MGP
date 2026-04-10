print("------------------------------------------------------------------------------------------------------------------\n")
print(" ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ BIENVENUE SUR LE CALCULATEUR DE MGP ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")
print("------------------------------------------------------------------------------------------------------------------\n")

#correspondance cote-points pour les etudiants de l'Universite de Yaounde 1
correspondance = [['A',4.00], ['A-',3.70], ['B+',3.30], ['B',3.00], ['B-',2.70], ['C+',2.30], ['C',2.00], 
           ['C-',1.70], ['D+',1.30], ['D',1.00]]
    
nbpers = int(input("Entrer le nombre d'etudiants dont on veut calculer la MGP:"))
while True:
    if nbpers <= 0:
        print("Entrer un nombre positif!")
        nbpers = int(input("Entrer le nombre d'etudiants dont on veut calculer la MGP:"))
        continue
    else:
        break

nbre = int(input("Entrer le nombre de matieres: "))
while True:
    if nbre <= 0:
        print("Entrer un nombre positif!")
        nbre = int(input("Entrer le nombre de matieres: "))
        continue
    else:
        break
print()
    
for j in range(nbpers):  
    print("********************************************* Concernant l'etudiant {} ********************************************\n".format(j+1))  
    collecte = []
    traitement = []
    somme_coef = 0
    somme_note = 0
    mgp = 0
    note_sur20 = 0
    for i in range(nbre):
        matiere = input("Entrer l'intitule de la matiere {}: ".format(i+1))
        coef = int(input("Entrer le coefficient correspondant: "))
        mention = input("Entrer la mention obtenue(ex: A): ")
        ligne = [matiere,coef,mention]
        collecte.append(ligne)#contient des sous listes de 3 valeurs chacunes
        print()


    for i in range(len(collecte)):
        for j in range(len(correspondance)):
            if collecte[i][2] == correspondance[j][0]:
                note = correspondance[j][1]
                coef = collecte[i][1]
                valeurs = [note,coef]
                traitement.append(valeurs)#contient note et coef correspondant
   
    for i in range(len(traitement)):
        somme_note += traitement[i][0]*traitement[i][1]#multiplie note et coef puis somme
        somme_coef += traitement[i][1]

    mgp = somme_note / somme_coef
    print("Votre MGP sur 4 est: ",mgp)
    note_sur20 = mgp*5
    print("La note correspondante sur 20 est: ", note_sur20)
    print()









