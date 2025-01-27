from sqlalchemy import create_engine, Column, Integer, Text
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///chat.db")
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

class Mensaje(Base):
  __tablename__ = "mensajes"

  id = Column(Integer, primary_key=True)
  rol = Column(Text)
  contenido = Column(Text)

Base.metadata.create_all(engine)
