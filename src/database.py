from sqlalchemy.orm import declarative_base
from .config import Config
import sqlalchemy
from sqlalchemy.orm import sessionmaker


DB_URI = Config.SQLALCHEMY_DATABASE_URI

engine = sqlalchemy.create_engine(DB_URI, echo=True)
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)


base = declarative_base()

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()