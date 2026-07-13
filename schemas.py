from pydantic import BaseModel

class OrderCreateDTO(BaseModel):
    customer_name = str
    product_code = str
    total_amount = str