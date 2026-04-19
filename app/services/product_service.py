from typing import Literal
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.schemas.product_schema import ProductCreate, ProductUpdate
from app.crud.product_crud import (
    create_product,
    get_products,
    get_product_by_id,
    update_product,
    delete_product,
)

ProductSort = Literal[
    "id_asc",
    "id_desc",
    "name_asc",
    "name_desc",
    "price_asc",
    "price_desc",
]


def create_product_service(db: Session, product: ProductCreate):
    return create_product(db, product)


def list_products_service(
    db: Session,
    min_price: float | None = None,
    max_price: float | None = None,
    page: int = 1,
    size: int = 10,
    sort: ProductSort = "id_asc",
):
    if (
        min_price is not None
        and max_price is not None
        and min_price > max_price
    ):
        raise HTTPException(
            status_code=400,
            detail="`min_price` cannot be greater than `max_price`.",
        )

    return get_products(
        db=db,
        min_price=min_price,
        max_price=max_price,
        page=page,
        size=size,
        sort=sort,
    )


def get_product_by_id_service(db: Session, product_id: int):
    return get_product_by_id(db, product_id)


def update_product_service(
    db: Session,
    product_id: int,
    product_data: ProductUpdate,
):
    return update_product(db, product_id, product_data)


def delete_product_service(db: Session, product_id: int):
    return delete_product(db, product_id)
