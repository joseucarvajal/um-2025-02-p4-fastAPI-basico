from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from typing import List
import uvicorn

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./products.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Product model
class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    precio = Column(Float)

# Create tables
Base.metadata.create_all(bind=engine)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# FastAPI app
app = FastAPI(title="Product API", version="1.0.0")

# CORS configuration
origins = [
    "http://localhost:3000",  # React default port
    "http://localhost:4200",  # Angular default port
    "http://localhost:5173",  # Vite default port
    "http://localhost:8080",  # Vue default port
    "*",  # Allow all origins (use with caution in production)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # List of allowed origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Pydantic models
class ProductCreate(BaseModel):
    nombre: str
    precio: float

class ProductResponse(BaseModel):
    id: int
    nombre: str
    precio: float
    
    class Config:
        from_attributes = True

@app.post("/products/", response_model=ProductResponse)
async def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    """Create a new product"""
    db_product = Product(nombre=product.nombre, precio=product.precio)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@app.get("/products/", response_model=List[ProductResponse])
async def list_products(db: Session = Depends(get_db)):
    """List all products"""
    products = db.query(Product).all()
    return products

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)