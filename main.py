from fastapi import FastAPI, Depends,HTTPException
from schemas import user as user
from schemas import userCreate as usercreate
from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
from models import User as user_model
Base.metadata.create_all(bind=engine)

app= FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/user",response_model=user)
def create_user(user: usercreate, db: Session = Depends(get_db)):
    db_user = user_model(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/user", response_model=list[user])
def read_users(db: Session = Depends(get_db)):
    return db.query(user_model).all()

@app.get("/user/{user_id}", response_model=user)
def read_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(user_model).filter(user_model.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.put("/user/{user_id}", response_model=user)
def update_user(user_id: int, user: usercreate, db: Session = Depends(get_db)):
    db_user = db.query(user_model).filter(user_model.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    for key, value in user.dict().items():
        setattr(db_user, key, value)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.delete("/user/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(user_model).filter(user_model.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(db_user)
    db.commit()
    return {"detail": "User deleted successfully"}
