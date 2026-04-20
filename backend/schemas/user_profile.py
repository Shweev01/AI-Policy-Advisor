from pydantic import BaseModel

class UserProfile(BaseModel):
    age:int
    gender:str
    category:str