from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas, crud
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Product Inventory API",
    description="REST API for managing product inventory with FastAPI and SQLite",
    version="1.0.0",
)


@app.post(
    "/products/",
    response_model=schemas.ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new product",
    responses={
        400: {"description": "Invalid input data or product already exists"},
        422: {"description": "Validation error"},
    },
)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_product(db, product)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@app.get(
    "/products/",
    response_model=List[schemas.ProductResponse],
    summary="List all products with pagination",
    responses={422: {"description": "Validation error"}},
)
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    if skip < 0:
        raise HTTPException(status_code=422, detail="Skip must be non-negative")
    if limit < 1 or limit > 1000:
        raise HTTPException(status_code=422, detail="Limit must be between 1 and 1000")
    return crud.get_products(db, skip=skip, limit=limit)


@app.get(
    "/products/{product_id}",
    response_model=schemas.ProductResponse,
    summary="Get a product by ID",
    responses={
        404: {"description": "Product not found"},
        422: {"description": "Validation error"},
    },
)
def read_product(product_id: int, db: Session = Depends(get_db)):
    if product_id <= 0:
        raise HTTPException(status_code=422, detail="Product ID must be positive")
    db_product = crud.get_product(db, product_id)
    if not db_product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return db_product


@app.put(
    "/products/{product_id}",
    response_model=schemas.ProductResponse,
    summary="Update a product",
    responses={
        400: {"description": "Product already exists with that name"},
        404: {"description": "Product not found"},
        422: {"description": "Validation error"},
    },
)
def update_product(
    product_id: int, product_update: schemas.ProductUpdate, db: Session = Depends(get_db)
):
    if product_id <= 0:
        raise HTTPException(status_code=422, detail="Product ID must be positive")
    try:
        db_product = crud.update_product(db, product_id, product_update)
        if not db_product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
        return db_product
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@app.delete(
    "/products/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a product",
    responses={
        404: {"description": "Product not found"},
        422: {"description": "Validation error"},
    },
)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    if product_id <= 0:
        raise HTTPException(status_code=422, detail="Product ID must be positive")
    success = crud.delete_product(db, product_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return None


@app.get("/health", summary="Health check endpoint")
def health_check():
    return {"status": "healthy"}