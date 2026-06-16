from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app import crud, schemas

router = APIRouter(prefix="/mechanics", tags=["Mechanics"])


@router.get("/", response_model=list[schemas.MechanicResponse])
def list_mechanics(service_id: Optional[int] = Query(None), db: Session = Depends(get_db)):
    return crud.get_mechanics(db, service_id=service_id)


@router.post("/", response_model=schemas.MechanicResponse)
def create_mechanic(mechanic: schemas.MechanicCreate, db: Session = Depends(get_db)):
    return crud.create_mechanic(db, mechanic)

@router.delete("/{id}")
def delete_mechanic(id: int, db: Session = Depends(get_db)):
    mechanic = crud.get_mechanic(db, id)
    if not mechanic:
        raise HTTPException(status_code=404, detail="Mechanic not found")
    db.delete(mechanic)
    db.commit()
    return {"detail": "Mechanic deleted"}
