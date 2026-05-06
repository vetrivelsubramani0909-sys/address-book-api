from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud, database, utils

database.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Address Book API")

@app.get("/")
def home():
    return {"message": "Address Book API is running"}

# Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create
@app.post("/addresses/", response_model=schemas.AddressResponse)
def create_address(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    return crud.create_address(db, address)

# Get all
@app.get("/addresses/", response_model=list[schemas.AddressResponse])
def get_addresses(db: Session = Depends(get_db)):
    return crud.get_addresses(db)

# Update
@app.put("/addresses/{address_id}", response_model=schemas.AddressResponse)
def update_address(address_id: int, address: schemas.AddressUpdate, db: Session = Depends(get_db)):
    updated = crud.update_address(db, address_id, address)
    if not updated:
        raise HTTPException(status_code=404, detail="Address not found")
    return updated

# Delete
@app.delete("/addresses/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_address(db, address_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Address not found")
    return {"message": "Deleted successfully"}

# Distance Filter
@app.get("/addresses/nearby/")
def get_nearby_addresses(lat: float, lon: float, distance: float, db: Session = Depends(get_db)):
    all_addresses = crud.get_addresses(db)

    result = []
    for addr in all_addresses:
        dist = utils.haversine(lat, lon, addr.latitude, addr.longitude)
        if dist <= distance:
            result.append(addr)

    return result