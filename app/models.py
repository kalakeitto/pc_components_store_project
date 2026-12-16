from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

class User(Base):
    __tablename__ = "users"

class Product(Base):
    __tablename__ = "products"

class Order(Base):
    __tablename__ = "orders"

class OrderItem(Base):
    __tablename__ = "order_items"