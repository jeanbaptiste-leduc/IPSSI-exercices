from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///chinook.db", echo=False)
SessionLocal = sessionmaker(engine)
