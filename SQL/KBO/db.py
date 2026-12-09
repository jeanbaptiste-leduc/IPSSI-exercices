from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///kbo.db", echo=False)
SessionLocal =sessionmaker(engine)