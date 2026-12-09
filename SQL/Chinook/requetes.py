from sqlalchemy import func, select

from db import SessionLocal
from modeles import Album, Artist, Genre, InvoiceLine, Playlist, Track


def artistes_par_ordre_alphabetique(session):
    requete = select(Artist).order_by(Artist.name)
    return session.scalars(requete).all()


def artistes_en_a(session):
    requete = select(Artist).where(Artist.name.like("A%"))
    return session.scalars(requete).all()


def morceaux_les_plus_longs(session):
    minutes = func.round(Track.milliseconds / 60000.0, 2).label("minutes")
    requete = (
        select(Track.name, minutes)
        .order_by(Track.milliseconds.desc())
        .limit(10)
    )
    return session.execute(requete).all()


def morceaux_par_genre(session):
    nb = func.count(Track.track_id).label("nb_morceaux")
    requete = (
        select(Genre.name, nb)
        .outerjoin(Genre.tracks)
        .group_by(Genre.genre_id)
        .order_by(nb.desc(), Genre.name)
    )
    return session.execute(requete).all()


def duree_moyenne_en_minutes(session):
    requete = select(func.round(func.avg(Track.milliseconds) / 60000.0, 2))
    return session.scalar(requete)


def albums_de_queen(session):
    requete = (
        select(Album)
        .join(Album.artist)
        .where(Artist.name == "Queen")
        .order_by(Album.title)
    )
    return session.scalars(requete).all()


def artistes_avec_le_plus_d_albums(session):
    nb = func.count(Album.album_id).label("nb_albums")
    requete = (
        select(Artist.name, nb)
        .join(Artist.albums)
        .group_by(Artist.artist_id)
        .order_by(nb.desc(), Artist.name)
        .limit(10)
    )
    return session.execute(requete).all()


def albums_les_plus_longs(session):
    duree = func.sum(Track.milliseconds)
    requete = (
        select(Album.title, func.round(duree / 60000.0, 2).label("minutes"))
        .join(Album.tracks)
        .group_by(Album.album_id)
        .order_by(duree.desc())
        .limit(5)
    )
    return session.execute(requete).all()


def nombre_de_morceaux_iron_maiden(session):
    requete = (
        select(func.count(Track.track_id))
        .join(Track.album)
        .join(Album.artist)
        .where(Artist.name == "Iron Maiden")
    )
    return session.scalar(requete)


def morceaux_de_la_playlist_brazilian_music(session):
    requete = (
        select(Track)
        .join(Track.playlists)
        .where(Playlist.name == "Brazilian Music")
        .order_by(Track.name)
    )
    return session.scalars(requete).all()


def genres_les_plus_rentables(session):
    revenu = func.sum(InvoiceLine.unit_price * InvoiceLine.quantity)
    requete = (
        select(Genre.name, func.round(revenu, 2).label("revenu"))
        .select_from(InvoiceLine)
        .join(InvoiceLine.track)
        .join(Track.genre)
        .group_by(Genre.genre_id)
        .order_by(revenu.desc())
        .limit(5)
    )
    return session.execute(requete).all()


def artistes_les_plus_rentables(session):
    revenu = func.sum(InvoiceLine.unit_price * InvoiceLine.quantity)
    requete = (
        select(Artist.name, func.round(revenu, 2).label("revenu"))
        .select_from(InvoiceLine)
        .join(InvoiceLine.track)
        .join(Track.album)
        .join(Album.artist)
        .group_by(Artist.artist_id)
        .order_by(revenu.desc())
        .limit(5)
    )
    return session.execute(requete).all()


if __name__ == "__main__":
    with SessionLocal() as session:

        ordre_artistes = artistes_par_ordre_alphabetique(session)
        print(f"1. Ordre alphabétique des artistes ({len(ordre_artistes)})")
        for artiste in ordre_artistes:
            print(f"     {artiste.name}")

        artistes_en_A = artistes_en_a(session)
        print(f"2. Artistes dont le nom commence par un A ({len(artistes_en_A)})")
        for artiste in artistes_en_A:
            print(f"   {artiste.name}")

        print("3. Les 10 morceaux les plus longs")
        for nom, minutes in morceaux_les_plus_longs(session):
            print(f"   {nom} : {minutes} min")

        print("4. Nombre de morceaux par genre")
        for nom, nb in morceaux_par_genre(session):
            print(f"   {nom} : {nb}")

        print(f"5. Durée moyenne d'un morceau : {duree_moyenne_en_minutes(session)} min")

        print("6. Albums de Queen")
        for album in albums_de_queen(session):
            print(f"   {album.title}")

        print("7. Les 10 artistes avec le plus d'albums")
        for nom, nb in artistes_avec_le_plus_d_albums(session):
            print(f"   {nom} : {nb} albums")

        print("8. Les 5 albums les plus longs")
        for titre, minutes in albums_les_plus_longs(session):
            print(f"   {titre} : {minutes} min")

        print(f"9. Morceaux d'Iron Maiden : {nombre_de_morceaux_iron_maiden(session)}")

        morceaux_brazil = morceaux_de_la_playlist_brazilian_music(session)
        print(f"10. Playlist « Brazilian Music » ({len(morceaux_brazil)} morceaux)")
        for morceau in morceaux_brazil:
            print(f"   {morceau.name}")

        print("11. Les 5 genres qui rapportent le plus")
        for nom, revenu in genres_les_plus_rentables(session):
            print(f"   {nom} : {revenu}")

        print("12. Les 5 artistes qui rapportent le plus")
        for nom, revenu in artistes_les_plus_rentables(session):
            print(f"   {nom} : {revenu}")
