from decimal import Decimal

from sqlalchemy import Column, ForeignKey, Numeric, String, Table
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


playlist_track = Table(
    "playlist_track",
    Base.metadata,
    Column("playlist_id", ForeignKey("playlists.playlist_id"), primary_key=True),
    Column("track_id", ForeignKey("tracks.track_id"), primary_key=True, index=True),
)


class Artist(Base):
    __tablename__ = "artists"

    artist_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), index=True)
    albums: Mapped[list["Album"]] = relationship(back_populates="artist")


class Album(Base):
    __tablename__ = "albums"

    album_id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(160))
    artist_id: Mapped[int] = mapped_column(ForeignKey("artists.artist_id"), index=True)
    artist: Mapped["Artist"] = relationship(back_populates="albums")
    tracks: Mapped[list["Track"]] = relationship(back_populates="album")


class Genre(Base):
    __tablename__ = "genres"

    genre_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    tracks: Mapped[list["Track"]] = relationship(back_populates="genre")


class Track(Base):
    __tablename__ = "tracks"

    track_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    album_id: Mapped[int] = mapped_column(ForeignKey("albums.album_id"), index=True)
    genre_id: Mapped[int] = mapped_column(ForeignKey("genres.genre_id"), index=True)
    composer: Mapped[str | None] = mapped_column(String(220)) 
    milliseconds: Mapped[int]
    unit_price: Mapped[Decimal] = mapped_column(Numeric(4, 2))
    album: Mapped["Album"] = relationship(back_populates="tracks")
    genre: Mapped["Genre"] = relationship(back_populates="tracks")
    playlists: Mapped[list["Playlist"]] = relationship(
        secondary=playlist_track, back_populates="tracks"
    )
    invoice_lines: Mapped[list["InvoiceLine"]] = relationship(back_populates="track")


class Playlist(Base):
    __tablename__ = "playlists"

    playlist_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), index=True)
    tracks: Mapped[list["Track"]] = relationship(
        secondary=playlist_track, back_populates="playlists"
    )


class InvoiceLine(Base):
    __tablename__ = "invoice_line"

    invoice_line_id: Mapped[int] = mapped_column(primary_key=True)
    invoice_id: Mapped[int] = mapped_column(index=True)
    track_id: Mapped[int] = mapped_column(ForeignKey("tracks.track_id"), index=True)
    unit_price: Mapped[Decimal] = mapped_column(Numeric(4, 2))
    quantity: Mapped[int]
    track: Mapped["Track"] = relationship(back_populates="invoice_lines")
