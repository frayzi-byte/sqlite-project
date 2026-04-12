from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.product_schema import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)
from app.crud.product_crud import (
    create_product,
    get_products,
    get_product_by_id,
    update_product,
    delete_product
)

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=ProductResponse)
def create_new_product(product : ProductCreate, db : Session = Depends(get_db)):
    return create_product(db, product)

@router.get("/", response_model=List[ProductResponse])
def list_products(db : Session = Depends(get_db)):
    return get_products(db)

@router.get("/{product_id}", response_model=ProductResponse)
def find_product(product_id : int, db : Session = Depends(get_db)):
    product = get_product_by_id(db, product_id)
    if not product:
        return HTTPException(status_code=404, detail="Product not found")
    return product

@router.put("/{product_id}", response_model=ProductResponse)
def edit_product(product_id : int, product : ProductUpdate, db : Session = Depends(get_db)):
    updated_product = update_product(db, product_id, product)
    if not updated_product:
        return HTTPException(status_code=404, detail="Product not found")
    return updated_product

@router.delete("/", response_model=ProductResponse)
def remove_product(product_id : int, db : Session = Depends(get_db)):
    deleted_product = delete_product(db, product_id)
    if not deleted_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return deleted_product