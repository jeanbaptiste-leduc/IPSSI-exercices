from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import date

class Base(DeclarativeBase):
    pass

class Code(Base):
    __tablename__ = "code"

    category: Mapped[str] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(primary_key=True)
    language: Mapped[str] = mapped_column(primary_key=True)
    description: Mapped[str]


class Enterprise(Base):
    __tablename__ = "enterprise"

    enterprise_number: Mapped[str] = mapped_column(primary_key=True)
    status: Mapped[str]
    juridical_situation: Mapped[str]
    type_of_enterprise: Mapped[str]
    juridical_form: Mapped[str | None]
    juridical_form_cac: Mapped[str | None]
    start_date: Mapped[date]


class Establishment(Base):
    __tablename__ = "establishment"

    establishment_number: Mapped[str] = mapped_column(primary_key=True)
    start_date: Mapped[date] 
    enterprise_number: Mapped[str] = mapped_column(ForeignKey("enterprise.enterprise_number"))

class Denomination(Base):
    __tablename__ = "denomination"

    id: Mapped[int] = mapped_column(primary_key=True)
    entity_number: Mapped[str] = mapped_column(index=True)
    language: Mapped[str]
    type_of_denomination: Mapped[str]
    denomination: Mapped[str]


class Address(Base):
    __tablename__ = "address"

    id: Mapped[int] = mapped_column(primary_key=True)
    entity_number: Mapped[str] = mapped_column(index=True)
    type_of_address: Mapped[str]
    country_nl: Mapped[str | None]
    country_fr: Mapped[str | None]
    zipcode: Mapped[str | None]
    municipality_nl: Mapped[str | None]
    municipality_fr: Mapped[str | None] = mapped_column(index=True)
    street_nl: Mapped[str | None]
    street_fr: Mapped[str | None]
    house_number: Mapped[str | None]
    box: Mapped[str | None]
    extra_address_info: Mapped[str | None]
    date_striking_off: Mapped[date | None]


class Contact(Base):
    __tablename__ = "contact"

    id: Mapped[int] = mapped_column(primary_key=True)
    entity_number: Mapped[str] = mapped_column(index=True)
    entity_contact: Mapped[str]
    contact_type: Mapped[str]
    value: Mapped[str]


class Activity(Base):
    __tablename__ = "activity"

    id: Mapped[int] = mapped_column(primary_key=True)
    entity_number: Mapped[str] = mapped_column(index=True)
    activity_group: Mapped[str]
    nace_version: Mapped[str]
    nace_code: Mapped[str] 
    classification: Mapped[str]

