from sqlalchemy import Column, Integer, String, Float, DateTime, create_engine
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class TokopediaItem(Base):
    __tablename__ = 'tokopedia_items'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(String)
    rating = Column(String)
    search_phrase = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<TokopediaItem(name='{self.name}', price='{self.price}', rating='{self.rating}')>"
