from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.config import DATABASE_URL

engine = create_engine(DATABASE_URL, future=True)

Session = sessionmaker(bind=engine)
