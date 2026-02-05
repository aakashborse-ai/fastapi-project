
from sqlalchemy.orm import Session
from .. import models,schemas
from fastapi import HTTPException,status,Response
from .. hashing import Hash



def create(request: schemas.User, db: Session):
    new_user = models.User(
        username=request.username,
        email=request.email,
        password=Hash.bcrypt(request.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def show(id:int,db:Session):
    user=db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"USer with id {id} not found"
        )
    return user


def get_all(db:Session):
     users=db.query(models.User).all()
     return users

def destroy(id:int,db:Session):
    user = db.query(models.User).filter(models.User.id == id)

    if not user.first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {id} not found"
        )

    user.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)