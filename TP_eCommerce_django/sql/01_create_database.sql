CREATE USER users_user WITH PASSWORD 'ton_mot_de_passe'

CREATE DATABASE users_db
    OWNER users_user
    ENCODING 'UTF8'
    TEMPLATE template0;
