from pydantic import BaseModel,Field
from enum import Enum

class namechk(Enum):
    MOBILE= "mobile"
    CHARGER = "charger"

class Item(BaseModel):
    name : str=  Field(...,max_length=15)
    price : int =Field(...,ge=0)
    brand : str