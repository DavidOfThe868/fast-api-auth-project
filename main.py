from fastapi import FastAPI,Depends,HTTPException
from schemas import UserCreate,UserResponse,PostCreate,PostResponse,UserWithPosts,UserLogin,Token
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import User, Base, Post
from auth import hash_password, verify_password, create_access_token, get_current_user
import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/me")
def get_current_user_info(current_user:dict=Depends(get_current_user)):
    return {"user":current_user}

@app.get("/protected")
def protected_route(current_user:dict=Depends(get_current_user)):
    return {"message":"this is a protected route","user_id":current_user["user_id"]}

@app.post("/login",response_model=Token)
def login(user_data:UserLogin, db:Session=Depends(get_db)):
    #find user by email
    user = db.query(User).filter(User.email==user_data.email).first()

    #checks if user exist and password is correct
    if not user or not verify_password(user_data.password,user.password):
        raise HTTPException(status_code=404,detail="invalid Credentials")

    #creates token with user info
    access_token=create_access_token(data={"sub":user.email,"user_id":user.id})

    return {"access_token":access_token,"token_type":"bearer"}

@app.post("/users/{user_id}/post",response_model=PostResponse)
def create_post(user_id:int, post:PostCreate, db:Session=Depends(get_db)):
    user = db.query(User).filter(User.id==user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="user not found")

    new_post = Post(title=post.title,content=post.content,user_id=user_id)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@app.get("/users/{user_id}/posts", response_model=UserWithPosts)
def get_user_with_posts(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/users/",response_model=UserResponse)
def create_user(user:UserCreate,db:Session=Depends(get_db)):
    hashed_pass = hash_password(user.password)
    new_user = User(name=user.name,email=user.email, password=hashed_pass)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get("/users/",response_model=list[UserResponse])
def get_users(db:Session = Depends(get_db)):
    users = db.query(User).all()
    return users

@app.get("/users/{user_id}",response_model=UserResponse)
def get_user(user_id:int, db:Session=Depends(get_db)):
    user = db.query(User).filter(User.id==user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="user not found")
    return user

@app.put("/users/{user_id}",response_model=UserResponse)
def update_user(user_id:int,user:UserCreate,db:Session= Depends(get_db)):
    db_user=db.query(User).filter(User.id==user_id).first()
    if not db_user:
        raise HTTPException(status_code=404,detail="user not found")
    
    db_user.name=user.name
    db_user.email=user.email
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.delete("/users/{user_id}")
def delete_user(user_id:int, db:Session=Depends(get_db)):
    user = db.query(User).filter(User.id==user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="user not found")
    
    db.delete(user)
    db.commit()
    return{"message":f"user {user_id} deleted"}