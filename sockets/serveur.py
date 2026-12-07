import socket
import threading 

HOTE = "127.0.0.1"
PORT = 6000

def demander_pseudo(pseudo, conn):
    while True:
        conn.sendall("Choisissez un pseudo >\n".encode("utf-8"))
        pseudo_client = pseudo.readline().strip()
        if pseudo_client != "":
            conn.sendall(f"Bienvenue {pseudo_client}! \n".encode("utf-8"))
            return pseudo_client
        conn.sendall("Pseudo invalide. \n".encode("utf-8"))

def choix_client(choix, conn):
    while True:
        conn.sendall("1 : écrire un message   2 : voir la conversation >\n".encode("utf-8"))
        choix_client = choix.readline().strip()
        if choix_client == "1": 
            conn.sendall("Veuillez saisir votre message: >\n".encode("utf-8"))
            message = choix.readline().strip()
            conn.sendall("Message envoyé\n".encode("utf-8"))
        elif choix_client == "2":
            conn.sendall("Voici la conversation\n".encode("utf-8"))
        else: 
            conn.sendall("Choix invalide\n".encode("utf-8"))
    


def gerer_client(conn, numero, adresse):    
    print(f"[client {numero}] connecté depuis {adresse}")
    with conn, conn.makefile("r", encoding="utf-8") as lignes:
        demander_pseudo(lignes, conn)
        choix_client(lignes, conn)
    print(f"[client {numero}] déconnecté")


serveur = socket.create_server((HOTE, PORT))
serveur.settimeout(1)
print(f"Serveur en écoute sur {HOTE}:{PORT} (Ctrl+C pour arrêter)")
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