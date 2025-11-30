from sqlalchemy.orm import Session
from models import Contacts
from schema import ContactCreate, ContactOut
from fastapi import FastAPI, Depends, HTTPException
from database import Base, engine, SessionLocal


def get_contacts(db: Session):
    return db.query(Contacts).all()

def get_contacts_by_id(db: Session, id: int):
    return db.query(Contacts).filter(id = id)

def create_contacts(db: Session, data: ContactCreate):
    db_contact = Contacts(name=data.name, email=data.email, message=data.message)
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact

# Endpoints

app = FastAPI()

Base.metadata.create_all(bind=engine)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/contacts", response_model=list[ContactOut])
def contacts(db=Depends(get_db)):
    return get_contacts(db)

@app.post("/contacts", )
def create_contact(data: ContactCreate, db = Depends(get_db)):
    create_contacts(db, data)
    return {"status": 'success'}