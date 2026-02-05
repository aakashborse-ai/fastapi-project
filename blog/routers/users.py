from fastapi import APIRouter,Depends,status,HTTPException,Response
from .. import schemas,models,database
from sqlalchemy.orm import Session
from typing import List
from .. hashing import Hash
from .. repository import user

router=APIRouter(
    prefix="/user",
    tags=['users']
)
get_db=database.get_db




@router.post('/',status_code=status.HTTP_201_CREATED,response_model=schemas.ShowUser)

def create_user(request: schemas.User, db: Session = Depends(get_db)):
    # hashed_password = pwd_context.hash(request.password)
    # new_user = models.User(
    #     username=request.username,
    #     email=request.email,
    #     password=Hash.bcrypt(request.password)
    # )
    # db.add(new_user)
    # db.commit()
    # db.refresh(new_user)
    # return new_user
    return user.create(request,db)



@router.get('/{id}',response_model=schemas.ShowUser)
def get_user(id:int,db: Session = Depends(get_db)):
    # user=db.query(models.User).filter(models.User.id == id).first()
    # if not user:
    #     raise HTTPException(
    #         status_code=status.HTTP_404_NOT_FOUND,
    #         detail=f"USer with id {id} not found"
    #     )
    # return user
    return user.show(id,db)



@router.get('/',response_model=list[schemas.ShowUser])
def user_all(db: Session=Depends(get_db)):
    return user.get_all(db)
   

@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def user_delete(id: int, db: Session = Depends(get_db)):
    # user = db.query(models.User).filter(models.User.id == id)

    # if not user.first():
    #     raise HTTPException(
    #         status_code=status.HTTP_404_NOT_FOUND,
    #         detail=f"User with id {id} not found"
    #     )

    # user.delete(synchronize_session=False)
    # db.commit()
    # return Response(status_code=status.HTTP_204_NO_CONTENT)
    return user.destroy(id,db)
