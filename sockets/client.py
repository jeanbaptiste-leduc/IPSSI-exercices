import socket
import sys

HOTE = "127.0.0.1"
PORT = 6000


def ecouter(lignes):
    while True:
        recu = lignes.readline()
        if recu=="":
            raise ConnectionResetError
        texte = recu.rstrip()        
        if texte.endswith(">"):
            print(texte, end=" ", flush=True)
            break
        print(texte) 



try:
    client = socket.create_connection((HOTE, PORT))
except ConnectionRefusedError:
    print(f"Connexion refusée : aucun serveur sur {HOTE}:{PORT}.")
    print("Lancez d'abord 'python serveur.py' dans un autre terminal.")
    raise SystemExit(1)

# print("Connecté. Chaque ligne tapée est envoyée au serveur.")
# print("Pour quitter : Ctrl+D (Linux, macOS) ou Ctrl+Z puis Entrée (Windows).")


try:
    with client:
        lignes = client.makefile("r", encoding="utf-8")
        ecouter(lignes)
        for ligne in sys.stdin:
            client.sendall(ligne.encode("utf-8"))
            ecouter(lignes)
except (ConnectionResetError, BrokenPipeError):
    print("Le serveur a fermé la connexion.")
except KeyboardInterrupt:
    pass