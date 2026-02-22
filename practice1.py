from pydantic import BaseModel #type : ignore
from typing import List
from datetime import datetime
 
# class Address(BaseModel):
#     street: str
#     city: str
#     zip_code: str

# class User(BaseModel):
#     id: int
#     name: str
#     email: str
#     is_active: bool = True
#     address : Address
#     createdAt : datetime
#     tags : List[str] = []


# user_object = User(
#     id = "1",
#     name = "sumit",
#     email = "sumit@gmail.com",
#     address = Address(
#         street = "lambha",
#         city  =  "ahmedabad",
#         zip_code = "1012"
#     ),
#     createdAt = datetime(2026,2,17,12,10)


# )

# print("user object : ",user_object)
# print("user object : ",type(user_object))
# print("user object : ",user_object.id)
# print("\nuser object : ",user_object.address)
# for i in user_object:
#     print(i)




from pydantic import BaseModel, Field
from typing import List, Dict, Optional

# pydantic field example 

# class Cards(BaseModel):
#     id : int = "top"
#     # card_name : str = Field(..., min_length=3,max_length=10,description="Employee name",example="Hitesh kumar")
#     card_name : str = Field(..., description="The unique username of the user.")
#     items : List[str]
#     money : float = Field(..., ge=1000)
#     quantities : Dict[str, int] # = None
#     image_url : Optional[str] = "cow"


# card_object = Cards(
#     # id = "2",
#     card_name = "zomato",
#     items = ["books", "toy"],
#     quantities  = {"toy" : 2},
#     # image_url = "4a",
#     money = 2000

# )

# print("card object : ", card_object)


# field validator example 
from pydantic import BaseModel, field_validator

# class User(BaseModel):
#     id: int
#     username: str
#     @field_validator('username')
#     def username_length(cls,v):
#         if len(v) < 4:
#             raise ValueError("Value must be at least 4 charactor")
#         return v
# user_object = User(
#     id = "1",
#     username = "sumit34"
#     )

# print("user object : ", user_object)


# model validator example  
# from pydantic import BaseModel, model_validator

# class SignupData(BaseModel):
#     password : str 
#     confirm_password : str
#     @model_validator(mode='after')
#     # @model_validator(mode='before')
#     def password_check(cls,values):
#         if values.password != values.confirm_password:
#             raise ValueError("password not match....| ")
#         return values
# user_object = SignupData(
#     password = "sumit34",
#     confirm_password = "sumit34"
#     )
# print("user object : ", user_object)


# computed field and property is add extra field example  
from pydantic import BaseModel, computed_field

# class Product(BaseModel):
#     price : float 
#     quantity : int
#     @computed_field  # this is show model instant and model dump and json
#     @property
#     def total_price(self) -> float:
#         return self.price*self.quantity
# user_object = Product(
#     price = 2.5,
#     quantity = 3
#     )

# print("user object : ", user_object)
# user_model = user_object.model_dump()
# print("user model : ", user_model)

# user_model = user_object.model_dump_json()
# print("user model : ", user_model)


# model_rebuild for multiple time calling same class and list or dictionary inside same data repite example.  
from pydantic import BaseModel, computed_field
from typing import Optional, List

class Comment(BaseModel):
    id : int 
    content : str = None
    replies : Optional[List['Comment']] = None
Comment.model_rebuild()
user_object = Comment(
    id = 2,
    content = "vivek blogs",
    replies = [
        {"id": 4, "content":"i read book"},
        {"id": 5, "replies": [{"id": 6}]}
    ]   
    )

print("user object : ", user_object)
# user_model = user_object.model_dump()
# print("user model : ", user_model)

# user_model = user_object.model_dump_json()
# print("user model : ", user_model)
