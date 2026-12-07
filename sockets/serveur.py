import socket
import threading 
from datetime import datetime

HOTE = "127.0.0.1"
PORT = 6000
conversation = []

def demander_pseudo(pseudo, conn):
    while True:
        conn.sendall("Choisissez un pseudo >\n".encode("utf-8"))
        pseudo_client = pseudo.readline().strip()

        if pseudo_client != "":
            conn.sendall(f"Bienvenue {pseudo_client} ! \n".encode("utf-8"))
            return pseudo_client
        conn.sendall("Pseudo invalide.\n".encode("utf-8"))



def choix_client(choix, conn, pseudo):
    while True:
        conn.sendall("1 : écrire un message   2 : voir la conversation >\n".encode("utf-8"))
        choix_client = choix.readline().strip()

        if choix_client == "1": 
            conn.sendall("Votre message >\n".encode("utf-8"))
            message = choix.readline().strip().rstrip("> ")
            if message== "":
                conn.sendall("Message vide.\n".encode("utf-8"))
            else:
                maintenant = datetime.now().strftime("%H:%M")
                lignes = f"[{maintenant}] {pseudo} : {message}"
                conversation.append(lignes)
                print(lignes)
                conn.sendall("Message envoyé.\n".encode("utf-8"))   

        elif choix_client == "2":
            conn.sendall("--- conversation ---\n".encode("utf-8"))
            for element in conversation:
                conn.sendall(f"{element} \n".encode("utf-8"))
            conn.sendall("--- fin ---\n".encode("utf-8"))
            
        else: 
            conn.sendall("Choix invalide.\n".encode("utf-8"))


def gerer_client(conn, numero, adresse):    
    with conn, conn.makefile("r", encoding="utf-8") as lignes:
        pseudo = demander_pseudo(lignes, conn)
        arrivee = f"*** {pseudo} s'est connecté(e)"
        conversation.append(arrivee)
        print(arrivee)
        choix_client(lignes, conn, pseudo)
    print(f"[client {numero}] déconnecté")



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