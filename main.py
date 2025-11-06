from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
import models

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/seed")
def seed_data(db: Session = Depends(get_db)):

    c1 = models.Customer(name="Akash", email="akash@mail.com", city="London")
    c2 = models.Customer(name="Adith", email="Adith@mail.com", city="New York")

    p1 = models.Product(name="Laptop", category="Electronics", price=75000)
    p2 = models.Product(name="Headphones", category="Electronics", price=2000)
    p3 = models.Product(name="Shoes", category="Fashion", price=4000)

    o1 = models.Order(order_date="2025-11-01", customer=c1)
    o2 = models.Order(order_date="2025-11-02", customer=c2)
    o3 = models.Order(order_date="2025-11-03", customer=c1)

    o1.products = [p1, p2]
    o2.products = [p2, p3]
    o3.products = [p1, p3]
    db.add_all([c1, c2, p1, p2, p3, o1, o2])
    db.commit()
    return {"status": "seeded"}

@app.get("/orders")
def get_orders(db: Session = Depends(get_db)):
    return db.query(models.Order).all()


@app.get("/orders/{order_id}/products")
def get_order_products(order_id: int, db: Session = Depends(get_db)):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    return order.products


@app.get("/products/filter")
def filter_products(category: str, min_price: float, max_price: float, db: Session = Depends(get_db)):
    products = db.query(models.Product).filter(
        models.Product.category == category,
        models.Product.price.between(min_price, max_price)
    ).all()
    return products

@app.get("/customers/{customer_id}/orders")
def get_customer_orders(customer_id: int, db: Session = Depends(get_db)):
    return db.query(models.Order).filter(models.Order.customer_id == customer_id).all()


from sqlalchemy import select

@app.get("/customers-products")
def get_customers_with_products(db: Session = Depends(get_db)):
    results = db.query(models.Customer.name, models.Product.name)\
        .join(models.Order, models.Customer.id == models.Order.customer_id)\
        .join(models.order_items, models.Order.id == models.order_items.c.order_id)\
        .join(models.Product, models.Product.id == models.order_items.c.product_id)\
        .all()
    print(results)
    return [{"customer": c, "product": p} for c, p in results]



