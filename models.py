from database import Base
from sqlalchemy import Column, Integer, String, Float

class OrderModel(Base):
    __tablename__ = "orders"

    id = Column.primary_key=True, autoincrement=True
    customer_name = Column(String(100), nullable=False)
    product_code = Column(String(100), nullable=False)
    total_amount = Column(Float(100), nullable=False)
    status = Column(String(100), nullable=False)

