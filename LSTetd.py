#Pour importer fichye csv a
import csv
#Pou fe machin nan tcheke si gen yon fichye csv ki egziste deja
import os

#Lis ki pral resevwa done yo
#lis = [["NOM ETUDIANTS","NOTE SUR 100"]]

VerifFile = os.path.isfile("ETD.csv")
#Nou kreye yon lis vid ki pou pran done yo
lis = []

print("------ ENREGISTRER ETUDIANT ------\n")

#Boucle k ap permet ou antre done yo nan tablo a
while True:
    Nom = input("Le nom de l'etudiant : \n ------ TAPER fin POUR QUITTER.\n")
    if Nom.lower() == "fin":
        break
    Note = int(input(f"Note de l'etudiant {Nom}:\n"))
    if Note >= 60:
        Mention = "Admis"
    else:
        Mention = "Echoue"
    
    Moyenne = float((Note/100)*100)

    #Code ki permet ou ajoute done nan tablo a (sa ke ou te tape yo a)
    lis.append([Nom, Note, Mention, Moyenne])

#Code ki kreye fichye csv a ak done etudyan yo
with open("ETD.csv", mode="a", newline="", encoding="utf-8") as fich:
    rem = csv.writer(fich)
    
    #Code ki verifye si fichye a egziste
    if not VerifFile:
        #Code ki kreye antet pou tablo a, sil pat jwenn ki egziste deja
        rem.writerow(["Nom", "Note", "Mention", "Moyenne %"])
    rem.writerows(lis)

#Code ki afiche ki di travay la fet ak success
print("------ SUCESS ------\n")

#Code ki afiche raport, oubyen lis etudyan yo
with open("ETD.csv", mode="r", encoding="utf-8") as rap:
    rapo = csv.reader(rap)

    for lin in rapo:
        Nom = lin[0]
        Note = lin[1]
        Mention = lin[2]
        Moyenne = lin[3]

        #Code pour afficher lis etidyan yo
        print(Nom, Note, Mention, Moyenne)