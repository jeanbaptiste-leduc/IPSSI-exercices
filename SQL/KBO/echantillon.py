import csv
from pathlib import Path

SOURCE = Path("data")
SORTIE = Path("data_echantillon")
UNE_SUR = 99  


COLONNE_PROPRIETAIRE = {
    "establishment.csv": "EnterpriseNumber",
    "branch.csv": "EnterpriseNumber",
}
FICHIERS_PAR_ENTITE = ["denomination.csv", "address.csv", "contact.csv", "activity.csv"]


def copier_si(nom_fichier, nom_colonne, numeros_a_garder):
    
    lues = gardees = 0
    with open(SOURCE / nom_fichier, newline="", encoding="utf-8-sig") as f_in, \
         open(SORTIE / nom_fichier, "w", newline="", encoding="utf-8") as f_out:
        lecteur = csv.reader(f_in)
        ecrivain = csv.writer(f_out)
        entetes = next(lecteur)
        ecrivain.writerow(entetes)
        position = entetes.index(nom_colonne)
        for ligne in lecteur:
            lues += 1
            if ligne[position] in numeros_a_garder:
                ecrivain.writerow(ligne)
                gardees += 1
    return lues, gardees


def main():
    SORTIE.mkdir(exist_ok=True) #exist_ok=True pour ne pas palnter si le dossier existe déjà

    entreprises = set() 
    with open(SOURCE / "enterprise.csv", newline="", encoding="utf-8-sig") as f_in, \
         open(SORTIE / "enterprise.csv", "w", newline="", encoding="utf-8") as f_out:
        lecteur = csv.reader(f_in)
        ecrivain = csv.writer(f_out)
        ecrivain.writerow(next(lecteur))
        for i, ligne in enumerate(lecteur):
            if i % UNE_SUR == 0:
                ecrivain.writerow(ligne)
                entreprises.add(ligne[0])
    print(f"enterprise.csv : {len(entreprises)} entreprises gardées")
 
    numeros = set(entreprises)

    for nom in ("establishment.csv", "branch.csv"):
        lues, gardees = copier_si(nom, COLONNE_PROPRIETAIRE[nom], entreprises)
        print(f"{nom} : {gardees} / {lues}")

    for nom in ("establishment.csv", "branch.csv"):
        with open(SORTIE / nom, newline="", encoding="utf-8") as f:
            lecteur = csv.reader(f)
            next(lecteur)
            for ligne in lecteur:
                numeros.add(ligne[0])

    for nom in FICHIERS_PAR_ENTITE:
        lues, gardees = copier_si(nom, "EntityNumber", numeros)
        print(f"{nom} : {gardees} / {lues}")

    for nom in ("code.csv", "meta.csv"):
        (SORTIE / nom).write_bytes((SOURCE / nom).read_bytes())
        print(f"{nom} : copié entièrement")


if __name__ == "__main__":
    main()
