import csv
from itertools import batched
from pathlib import Path

from sqlalchemy import insert

from db import SessionLocal, engine
from modeles import Base

DOSSIER_DATA = Path(__file__).parent / "data"
TAILLE_LOT = 1000


def convertir(colonne):
    type_python = colonne.type.python_type  # int, str ou Decimal

    def convertisseur(valeur):
        if valeur == "":
            return None
        return type_python(valeur)

    return convertisseur


def charger_csv(session, table, dossier=DOSSIER_DATA):
    chemin = dossier / f"{table.name}.csv"
    total = 0
    with open(chemin, encoding="utf-8-sig", newline="") as fichier:
        lecteur = csv.reader(fichier)
        entetes = next(lecteur)
        conversions = [convertir(table.c[nom]) for nom in entetes]

        for lot in batched(lecteur, TAILLE_LOT):
            lignes = [
                {nom: conversion(valeur) for nom, conversion, valeur in zip(entetes, conversions, ligne)}
                for ligne in lot
            ]
            session.execute(insert(table), lignes)
            total += len(lignes)
    return total


def charger_tout():    
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with SessionLocal.begin() as session:  
        for table in Base.metadata.sorted_tables:  
            nombre = charger_csv(session, table)
            print(f"{table.name} : {nombre} lignes")


if __name__ == "__main__":
    charger_tout()
