from sqlalchemy.orm import Session
from app.models.product_model import Product
from app.schemas.product_schema import ProductCreate, ProductUpdate


def create_product(db : Session, product : ProductCreate):
    db_product = Product(
        name = product.name,
        description = product.description,
        price = product.price
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_products(
    db: Session,
    min_price: float | None = None,
    max_price: float | None = None,
    page: int = 1,
    size: int = 10,
    sort: str = "id_asc",
):
    query = db.query(Product)

    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    sort_map = {
        "id_asc": Product.id.asc(),
        "id_desc": Product.id.desc(),
        "name_asc": Product.name.asc(),
        "name_desc": Product.name.desc(),
        "price_asc": Product.price.asc(),
        "price_desc": Product.price.desc(),
    }
    query = query.order_by(sort_map.get(sort, Product.id.asc()))

    offset = (page - 1) * size
    return query.offset(offset).limit(size).all()

def get_product_by_id(db : Session, product_id : int):
    return db.query(Product).filter(Product.id == product_id).first()

def update_product(db : Session, product_id : int, product_data : ProductUpdate,):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return None
    
    product.name = product_data.name
    product.description = product_data.description
    product.price = product_data.price

    db.commit()
    db.refresh(product)
    return product

def delete_product(db : Session, product_id : int):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return None
    
    db.delete(product)
    db.commit()
    return product
