from fastapi import FastAPI
from api import routes, models as api_models
from services.scheduler import scheduler
from db.database import Base, engine, SessionLocal
from db import models
from core.state import tracked_apis, next_due
from datetime import datetime
import asyncio

app = FastAPI()
app.include_router(routes.router)

@app.on_event("startup")
async def startup_event():
    # Create tables if not exist
    Base.metadata.create_all(bind=engine)

    # Load APIs from DB
    db = SessionLocal()
    apis = db.query(models.APITable).all()
    for api in apis:
        config = api_models.APIConfig.from_orm(api)   # ✅ convert ORM → APIConfig
        tracked_apis[config.name] = config
        next_due[config.name] = datetime.utcnow().timestamp()
    db.close()

    # Start scheduler
    asyncio.create_task(scheduler())
