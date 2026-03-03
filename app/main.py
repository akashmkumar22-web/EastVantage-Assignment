from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, SessionLocal
from .logger import setup_logger
import logging

models.Base.metadata.create_all(bind=engine)

setup_logger()
logger = logging.getLogger(__name__)

app = FastAPI(title="Address Book API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/addresses/", response_model=schemas.AddressOut)
def create_address(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    logger.info("Creating new address")
    return crud.create_address(db, address)

@app.get("/addresses/", response_model=list[schemas.AddressOut])
def read_addresses(db: Session = Depends(get_db)):
    logger.info("Fetching all addresses")
    return crud.get_addresses(db)

@app.put("/addresses/{address_id}", response_model=schemas.AddressOut)
def update_address(address_id: int, address: schemas.AddressUpdate, db: Session = Depends(get_db)):
    updated = crud.update_address(db, address_id, address)
    if not updated:
        raise HTTPException(status_code=404, detail="Address not found")
    logger.info(f"Updated address {address_id}")
    return updated

@app.delete("/addresses/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_address(db, address_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Address not found")
    logger.info(f"Deleted address {address_id}")
    return {"detail": "Address deleted"}

@app.get("/addresses/search/", response_model=list[schemas.AddressOut])
def search_addresses(lat: float, lon: float, distance_km: float, db: Session = Depends(get_db)):
    logger.info("Searching addresses within distance")
    return crud.get_addresses_within_distance(db, lat, lon, distance_km)