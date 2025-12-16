# server/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import products
import database

app = FastAPI()

# CORS - מאפשר חיבור ל-React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# כולל חיבור למסד הנתונים
database.Base.metadata.create_all(bind=database.engine)

# רואטרים
app.include_router(products.router, prefix="/api/products", tags=["Products"])

@app.get("/")
def read_root():
    return {"message": "ברוכים הבאים ל-API של הגרפולוגית"}
