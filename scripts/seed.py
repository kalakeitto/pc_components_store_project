from sqlalchemy import select

from app.database import Base, build_engine, build_session_factory
from app.models import Category, Product, User

CATEGORIES = ["Видеокарты", "Процессоры"]