# API REST de gestion d'utilisateurs (Django + DRF + PostgreSQL)

Aide-mémoire des **premières étapes d'un backend**

## Architecture

```
TP_eCommerce_django/
├── manage.py
├── requirements.txt      ← paquets Python
├── .env                  ← variables locales du projet
├── config/               ← le PROJET
│   ├── settings.py       ← configuration globale
│   └── urls.py           ← urlpatterns Globaux
├── users/                ← l'App
│   ├── models.py         ← la table (User)
│   ├── serializers.py    ← modèle <-> JSON
│   ├── views.py          ← la logique CRUD (UserViewSet)
│   ├── urls.py           ← urlpatterns Locaux
│   └── admin.py
└── sql/
    ├── 01_create_database.sql   ← utilisateur + base Postgres
    └── 02_insert_users.sql      ← 15 utilisateurs
```

Le chemin d'une requête : **config/urls.py → users/urls.py → views.py → serializers.py → models.py → Postgres**.

## Étapes:

1. **Créer la base Postgres** : éditer `sql/01_create_database.sql` (remplacer `ton_mot_de_passe`), puis
   `psql -U postgres -f sql/01_create_database.sql` (ou coller dans pgAdmin)
2. **Configurer l'accès** : compléter le fichier .env
3. **Environnement Python** (PowerShell) :
   ```powershell
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
4. **Créer les tables** : `python manage.py migrate`
   D'abord `python manage.py makemigrations` puis `migrate`
5. **Remplir la base** : `psql -U users_user -d users_db -f sql/02_insert_users.sql`
6. **Lancer le serveur** : `python manage.py runserver`

## Routes

Comme vu en cours les routes **statiques passent avant les routes à variable** (`users/` avant `users/<pk>/`).

| Méthode | URL                | Action             | Code attendu |
| ------- | ------------------ | ------------------ | ------------ |
| GET     | `/api/users/`      | lister             | 200          |
| POST    | `/api/users/`      | créer              | 201          |
| GET     | `/api/users/<id>/` | détail             | 200 / 404    |
| PUT     | `/api/users/<id>/` | remplacer          | 200          |
| PATCH   | `/api/users/<id>/` | modifier en partie | 200          |
| DELETE  | `/api/users/<id>/` | supprimer          | 204          |

Test rapide (PowerShell) :

```powershell
curl.exe http://127.0.0.1:8000/api/users/
curl.exe http://127.0.0.1:8000/api/users/1/
curl.exe -X POST http://127.0.0.1:8000/api/users/ -H "Content-Type: application/json" -d '{\"last_name\":\"TEST\",\"first_name\":\"Tom\",\"email\":\"t.test@mail.com\",\"phone\":\"0600000000\",\"address\":\"1, rue Test\",\"zip_code\":\"75001\",\"city\":\"Paris\",\"department\":\"IT\",\"job_title\":\"Testeur\"}'
```

L'interface navigable de DRF est aussi disponible dans le navigateur : <http://127.0.0.1:8000/api/users/>.

## Notes

- `phone` et `zip_code` sont des `CharField` pour conserver les zéros initiaux (`0612345678`, `06000`).
- `email` est unique : un second POST avec le même mail renvoie un **400**.
- Le `.env` est lu par un petit chargeur dans `config/settings.py` (pas de dépendance `python-dotenv`).
