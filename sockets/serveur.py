import socket
import threading 
from datetime import datetime
import sqlite3


HOTE = "127.0.0.1"
PORT = 6000
conversation = []
pseudos_connectes = []

def preparer_base():
    base = sqlite3.connect("chat.db")
    base.execute("CREATE TABLE IF NOT EXISTS conversation (ligne TEXT)")
    base.commit()
    base.close()

def enregistrer(ligne):
    base = sqlite3.connect("chat.db")
    base.execute("INSERT INTO conversation (ligne) VALUES (?)", (ligne,))
    base.commit()
    base.close()

def charger_conversation():
    base = sqlite3.connect("chat.db")
    for rangee in base.execute("SELECT ligne FROM conversation"):
        conversation.append(rangee[0])
    base.close()

def lire(lignes):
    recu = lignes.readline()
    if recu == "":
        raise ConnectionError     
    return recu.strip()



def demander_pseudo(pseudo, conn):
    while True:
        conn.sendall("Choisissez un pseudo >\n".encode("utf-8"))
        pseudo_client = lire(pseudo)
        if pseudo_client == "":
            conn.sendall("Pseudo invalide.\n".encode("utf-8"))
        elif pseudo_client in pseudos_connectes:
            conn.sendall(f"Ce pseudo est déjà connecté.\n".encode("utf-8"))
        else:
            pseudos_connectes.append(pseudo_client)
            conn.sendall(f"Bienvenue {pseudo_client} !\n".encode("utf-8"))
            return pseudo_client
        



def choix_client(choix, conn, pseudo):
    while True:
        conn.sendall("1 : écrire un message   2 : voir la conversation   3 : client(e)s connecté(e)s >\n".encode("utf-8"))
        choix_client = lire(choix)

        if choix_client == "1": 
            conn.sendall("Votre message >\n".encode("utf-8"))
            message = lire(choix).rstrip("> ")
            if message== "":
                conn.sendall("Message vide.\n".encode("utf-8"))
            else:
                maintenant = datetime.now().strftime("%H:%M")
                lignes = f"[{maintenant}] {pseudo} : {message}"
                conversation.append(lignes)
                enregistrer(lignes)
                print(lignes)
                conn.sendall("Message envoyé.\n".encode("utf-8"))   

        elif choix_client == "2":
            conn.sendall("--- conversation ---\n".encode("utf-8"))
            for element in conversation:
                conn.sendall(f"{element} \n".encode("utf-8"))
            conn.sendall("--- fin ---\n".encode("utf-8"))
        elif choix_client == "3":
            for element in pseudos_connectes:
                conn.sendall(f"{element} est en ligne\n".encode("utf-8"))
            conn.sendall(f"--- fin ---\n".encode("utf-8"))            
        else: 
            conn.sendall("Choix invalide.\n".encode("utf-8"))


def gerer_client(conn, numero, adresse):    
    with conn, conn.makefile("r", encoding="utf-8") as lignes:
        pseudo=""
        try:
            pseudo = demander_pseudo(lignes, conn)
            arrivee = f"*** {pseudo} s'est connecté(e)"
            conversation.append(arrivee)
            enregistrer(arrivee)
            print(arrivee)
            choix_client(lignes, conn, pseudo)
        except ConnectionError:
            if pseudo != "":
                depart= f"*** {pseudo} s'est déconnecté(e)"
                pseudos_connectes.remove(pseudo)
                conversation.append(depart)
                enregistrer(depart)
                print(depart)
    

preparer_base()
charger_conversation()
serveur = socket.create_server((HOTE, PORT))
serveur.settimeout(1)
print(f"Serveur en écoute sur {HOTE}:{PORT}")
numero = 0



while True:
    try:
        conn, adresse = serveur.accept()
    except TimeoutError:
        continue
    except KeyboardInterrupt:
        print("Serveur arrêté.")
        break
    numero += 1
    fil = threading.Thread(target=gerer_client, args=(conn, numero, adresse))
    fil.daemon = True
    fil.start()

serveur.close()