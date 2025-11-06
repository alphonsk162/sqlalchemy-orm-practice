from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table, CheckConstraint
from sqlalchemy.orm import relationship
from database import Base

order_items = Table(
    "order_items",
    Base.metadata,
    Column("order_id", ForeignKey("orders.id"), primary_key=True),
    Column("product_id", ForeignKey("products.id"), primary_key=True),
    Column("quantity", Integer, default=1)
)

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    email = Column(String(100), unique=True)
    city = Column(String(100))

    orders = relationship("Order", back_populates="customer")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_date = Column(String(50))
    customer_id = Column(Integer, ForeignKey("customers.id"))

    customer = relationship("Customer", back_populates="orders")
    products = relationship("Product", secondary=order_items, back_populates="orders")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    category = Column(String(100))
    price = Column(Float)
    available_quantity = Column(Integer, nullable=False, default=0)
    orders = relationship("Order", secondary=order_items, back_populates="products")

    __table_args__ = (
        CheckConstraint('available_quantity >= 0', name='check_available_quantity_positive'),
    )