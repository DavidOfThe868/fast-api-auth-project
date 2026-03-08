from pydantic import BaseModel,EmailStr

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str


class UserCreate(BaseModel):
    name:str
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    id:int
    name:str
    email:str
    password:str

class config:
    from_attributes=True

class PostCreate(BaseModel):
    title:str
    content:str


class PostResponse(BaseModel):
    id:int
    title:str
    content:str
    user_id:int

    class Config:
        from_attributes = True

class UserWithPosts(BaseModel):
    id:int
    name:str
    email:str
    password:str
    post:list[PostResponse] = []

    class Config:
        from_attributes = True