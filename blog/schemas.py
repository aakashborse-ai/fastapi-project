from pydantic import BaseModel
from typing import Optional,List


# For creating/updating blog (Input)
class BlogBase(BaseModel):
    title: str
    body : str   # used for input only

class Blog(BlogBase):

    class Config:
        from_attributes= True


# For showing blog (Output)


   
class User(BaseModel):
    username: str
    email: str
    password: str

    

class ShowUser(BaseModel):
    id: int
    username: str
    email: str
    blogs:List[Blog]=[]
    class Config:
       from_attributes= True

class ShowBlog(BaseModel):
    id: int
    title: str
    body: str      
    author: str
    user_id:int
    creator:ShowUser

class Config:
    from_attributes = True


class Login(BaseModel):
    username:str
    password:str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: str | None = None
