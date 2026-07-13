from sqlalchemy.orm import Session
from models import OrderModel
from fastapi import HTTPException
from schemas import OrderCreateDTO
# from sqlalchemy import SQLAlchemyErrol


#Lay toan bo
def get_all_order(db: Session):
    return db.query(OrderModel).all()

# #Lay chi tiet don hang theo status
# def get_order(order_id: int, db.Session):
#     result = db.query(OrderModel).filter(OrderModel.id = order_id)






