from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.product_schema import (
    ProductCreate,
    ProductUpdate,
    ProductResponse,
)
from app.services.product_service import (
    ProductSort,
    create_product_service,
    list_products_service,
    get_product_by_id_service,
    update_product_service,
    delete_product_service,
)

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=ProductResponse)
def create_new_product(product : ProductCreate, db : Session = Depends(get_db)):
    return create_product_service(db, product)

@router.get("/", response_model=List[ProductResponse])
def list_products(
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    sort: ProductSort = Query(default="id_asc"),
    db: Session = Depends(get_db),
):
    return list_products_service(
        db=db,
        min_price=min_price,
        max_price=max_price,
        page=page,
        size=size,
        sort=sort,
    )

@router.get("/{product_id}", response_model=ProductResponse)
def find_product(product_id : int, db : Session = Depends(get_db)):
    product = get_product_by_id_service(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.put("/{product_id}", response_model=ProductResponse)
def edit_product(product_id : int, product : ProductUpdate, db : Session = Depends(get_db)):
    updated_product = update_product_service(db, product_id, product)
    if not updated_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated_product

@router.delete("/{product_id}", response_model=ProductResponse)
def remove_product(product_id : int, db : Session = Depends(get_db)):
    deleted_product = delete_product_service(db, product_id)
    if not deleted_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return deleted_product
