from fastapi import FastAPI, status, Depends
from database import Base, engine, get_db
from sqlalchemy.orm import Session
# import models
# import services
# import schemas

app = FastAPI(
    title = "API QUẢN ĐƠN HÀNG"
)

Base.metadata.create_all(bind = engine)

@app.get("/")
def get_root():
    return "Server đang được khởi chạy"

# # 1. API Lấy danh sách toàn bộ
# @app.get("/orders", tags=["Order"], status_code=status.HTTP_200_OK)
# def get_all_order(db: Session = Depends(get_db)):
#     order_data = services.get_all_order(db)
#     return {
#         "message": "Lấy dữ liệu thành công",
#         "data": order_data
#     }


