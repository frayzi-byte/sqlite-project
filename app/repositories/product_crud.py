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

def get_products(db : Session):
    return db.query(Product).all()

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