from getpass import getpass

from sqlalchemy import create_engine
from sqlalchemy import desc
from sqlalchemy.orm import sessionmaker

from models import Base
from models import TokopediaItem
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def ConnectDatabase(user='scraper'):
    """Connect to the database using environment variables"""
    db_user = os.getenv('DB_USER', user)
    db_password = os.getenv('DB_PASSWORD')
    db_host = os.getenv('DB_HOST', 'localhost')
    db_port = os.getenv('DB_PORT', '5432')
    db_name = os.getenv('DB_NAME', 'scraper_db')
    
    connection_string = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
    return create_engine(connection_string)

def InitializePostgreSQLDatabase(engine):
    Base.metadata.create_all(engine)


def InsertTokopediaItem(engine, item: TokopediaItem):
    """Insert a new Tokopedia item into the database"""
    Session = sessionmaker(bind=engine)
    session = Session()
    try:
        session.add(item)
        session.commit()
    except Exception as e:
        print(f"Error inserting item: {e}")
        session.rollback()
    finally:
        session.close()


def InsertItem(
        engine, name, price, search_phrase, url, image, seller, brand, quantity, location, description):
    item = TokopediaItem(
        name, price, search_phrase, url, image, seller, brand, quantity, location, description)
    InsertTokopediaItem(engine, item)


def SelectAllTokopediaItems(engine):
    """Get all Tokopedia items from the database"""
    Session = sessionmaker(bind=engine)
    session = Session()
    try:
        result = session.query(TokopediaItem).all()
        return result
    finally:
        session.close()


def SelectTokopediaItems(engine, search_phrase):
    """Get Tokopedia items for a specific search phrase"""
    Session = sessionmaker(bind=engine)
    session = Session()
    try:
        result = session.query(TokopediaItem).filter(TokopediaItem.search_phrase == search_phrase).all()
        return result
    finally:
        session.close()


def GetAllSearchPhrases(engine):
    """Get all unique search phrases from the database"""
    Session = sessionmaker(bind=engine)
    session = Session()
    try:
        result = [r for (r,) in session.query(TokopediaItem.search_phrase).distinct() \
                 .order_by(desc(TokopediaItem.search_phrase))]
        return result
    finally:
        session.close()


def CountTokopediaItemWithSearchPhrase(engine, search_phrase):
    """Count items for a specific search phrase"""
    Session = sessionmaker(bind=engine)
    session = Session()
    try:
        result = session.query(TokopediaItem).filter(TokopediaItem.search_phrase == search_phrase).count()
        return result
    finally:
        session.close()


def CountExistingTokopediaItemWithSameName(engine, name):
    """Count items with the same name"""
    Session = sessionmaker(bind=engine)
    session = Session()
    try:
        count = session.query(TokopediaItem.name) \
            .filter(TokopediaItem.name == name) \
            .count()
        return count
    finally:
        session.close()


def CountExistingTokopediaItem(engine, tokopedia_item):
    """Count items with the same name and price"""
    Session = sessionmaker(bind=engine)
    session = Session()
    try:
        count = session.query(TokopediaItem.name) \
            .filter(TokopediaItem.name == tokopedia_item.name) \
            .filter(TokopediaItem.price == tokopedia_item.price) \
            .count()
        return count
    finally:
        session.close()
