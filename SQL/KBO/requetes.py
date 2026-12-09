from datetime import date, timedelta
from sqlalchemy import exists, func, select, text
from db import SessionLocal
from modeles import Activity, Address, Code, Contact, Denomination, Enterprise, Establishment


def entreprises_a_bruxelles(session):

    requete = (
        select(Enterprise.enterprise_number, Denomination.denomination)
        .join(Address, Address.entity_number == Enterprise.enterprise_number)
        .join(Denomination, Denomination.entity_number == Enterprise.enterprise_number)
        .where(Address.type_of_address == "REGO")          
        .where(Address.municipality_fr == "Bruxelles")
        .where(Denomination.language == "1")               
        .where(Denomination.type_of_denomination == "001") 
        .order_by(Enterprise.enterprise_number)
    )
    return session.execute(requete).all()


def entreprises_anciennes_sans_telephone(session):

    il_y_a_100_ans = date.today() - timedelta(days=36525) 
    a_un_telephone = exists().where(
        Contact.entity_number == Enterprise.enterprise_number,
        Contact.contact_type == "TEL",
    )
    requete = (
        select(Enterprise.enterprise_number, Enterprise.start_date)
        .where(Enterprise.status == "AC")
        .where(Enterprise.start_date < il_y_a_100_ans)
        .where(~a_un_telephone)
        .order_by(Enterprise.start_date)
    )
    return session.execute(requete).all()


def entreprises_avec_le_plus_d_etablissements(session):
    
    nombre = func.count(Establishment.establishment_number)
    requete = (
        select(Establishment.enterprise_number, nombre.label("nombre_etablissements"))
        .group_by(Establishment.enterprise_number)
        .order_by(nombre.desc(), Establishment.enterprise_number)
        .limit(10)
    )
    return session.execute(requete).all()


def entreprises_actives_par_forme_juridique(session):
    
    nombre = func.count(Enterprise.enterprise_number)
    requete = (
        select(Code.description, nombre.label("nombre_entreprises"))
        .join(Code, Code.code == Enterprise.juridical_form)
        .where(Code.category == "JuridicalForm")
        .where(Code.language == "FR")
        .where(Enterprise.status == "AC")
        .group_by(Code.description)
        .order_by(nombre.desc(), Code.description)
    )
    return session.execute(requete).all()


def code_restauration(session):
    
    requete = (
        select(Code.code)
        .where(Code.category == "Nace2025") 
        .where(Code.language == "FR")
        .where(Code.description == "Restauration à service complet")
    )
    return session.scalar(requete)


def requete_restaurants(code):
    
    return (
        select(Enterprise.enterprise_number)
        .join(Activity, Activity.entity_number == Enterprise.enterprise_number)
        .where(Activity.classification == "MAIN")
        .where(Activity.nace_version == "2025")
        .where(Activity.nace_code == code)
        .distinct()
        .order_by(Enterprise.enterprise_number)
    )


def entreprises_de_restauration(session):
    
    code = code_restauration(session)
    return session.execute(requete_restaurants(code)).all()


def comparer_plans(session):
    
    code = code_restauration(session)
    sql = str(requete_restaurants(code).compile(compile_kwargs={"literal_binds": True}))

    session.execute(text("DROP INDEX IF EXISTS ix_activity_nace_code"))  
    avant = session.execute(text("EXPLAIN QUERY PLAN " + sql)).all()

    session.execute(text("CREATE INDEX ix_activity_nace_code ON activity (nace_code)"))
    apres = session.execute(text("EXPLAIN QUERY PLAN " + sql)).all()
    session.commit()
    return avant, apres


if __name__ == "__main__":
    with SessionLocal() as session:
        q1 = entreprises_a_bruxelles(session)
        print(f"1. {len(q1)} entreprises avec siège social à Bruxelles, échantillon:")
        print(q1[:3])

        q2 = entreprises_anciennes_sans_telephone(session)
        print(f"2. {len(q2)} entreprises actives de plus de 100 ans sans téléphone, échantillon:")
        print(q2[:3])

        print("3. Les 10 entreprises avec le plus d'établissements :")
        for numero, nombre in entreprises_avec_le_plus_d_etablissements(session):
            print(f"   {numero} : {nombre}")

        print("4. Entreprises actives par forme juridique :")
        for forme, nombre in entreprises_actives_par_forme_juridique(session):
            print(f" {nombre:6} {forme}")

        q5 = entreprises_de_restauration(session)
        print(f"5. Code trouvé : {code_restauration(session)} ; {len(q5)} entreprises, échantillon:", q5[:3])

        avant, apres = comparer_plans(session)
        print("6. Plan AVANT l'index :")
        for ligne in avant:
            print("   ", ligne[-1])
        print("   Plan APRÈS l'index :")
        for ligne in apres:
            print("   ", ligne[-1])
