from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from api.models import APIConfig
from db import models, database
from core.state import tracked_apis, next_due

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/add_api")
def add_api(config: APIConfig, db: Session = Depends(get_db)):
    if db.query(models.APITable).filter(models.APITable.name == config.name).first():
        raise HTTPException(status_code=400, detail="API already exists")

    api = models.APITable(
        name=config.name,
        url=config.url,
        method=config.method,
        headers=config.headers,
        body=config.body,
        interval=config.interval,
        fields=config.fields,
    )
    db.add(api)
    db.commit()
    db.refresh(api)

    tracked_apis[api.name] = config
    next_due[api.name] = datetime.utcnow().timestamp()

    return {"msg": f"Added {api.name}"}

@router.delete("/remove_api/{name}")
def remove_api(name: str, db: Session = Depends(get_db)):
    api = db.query(models.APITable).filter(models.APITable.name == name).first()
    if not api:
        raise HTTPException(status_code=404, detail="Not found")

    db.delete(api)
    db.commit()

    tracked_apis.pop(name, None)
    next_due.pop(name, None)

    return {"msg": f"Removed {name}"}

@router.get("/list_apis")
def list_apis(db: Session = Depends(get_db)):
    apis = db.query(models.APITable).all()
    return apis
