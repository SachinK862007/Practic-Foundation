from pydantic import BaseModel

class CreateProduct(BaseModel):
    name : str
    price : float = 0.0
    category : str
    stock : int = 0