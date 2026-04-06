from fastapi import FastAPI
from app.database import Base, engine
from app.routes import user, finance, dashboard

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user.router)
app.include_router(finance.router)
app.include_router(dashboard.router)
