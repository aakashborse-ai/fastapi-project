from fastapi import FastAPI
# from . import schemas
from . import models
from . database import engine
# from sqlalchemy.orm import Session
# from typing import List
# from passlib.context import CryptContext
from  . routers import blog,users,authentication

# from . hashing import Hash 


app=FastAPI()

models.Base.metadata.create_all(bind=engine)
app.include_router(blog.router)
app.include_router(users.router)
app.include_router(authentication.router)


# def get_db():
#     db=SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


# @app.post('/blog',status_code=status.HTTP_201_CREATED,tags=['blogs'])
# def create(blog: schemas.Blog,db: Session=Depends(get_db)):
#     new_blog=models.Blog(title=blog.title, body=blog.body,  user_id=1, author="default author")
#     db.add(new_blog)   
#     db.commit()
#     db.refresh(new_blog)
#     return new_blog


# @app.put('/blog/{id}', status_code=status.HTTP_202_ACCEPTED,tags=['blogs'])
# def update_blog(id: int, blog: schemas.Blog, db: Session = Depends(get_db)):
#     existing_blog = db.query(models.Blog).filter(models.Blog.id == id).first()

#     if not existing_blog:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Blog with id {id} not found"
#         )

#     # Update fields
#     existing_blog.title = blog.title
#     existing_blog.body = blog.content

#     db.commit()
#     db.refresh(existing_blog)  # Refresh to get the updated object
#     return existing_blog



# # @app.get('/blog',response_model=list[schemas.ShowBlog],tags=['blogs'])
# # def all(db: Session=Depends(get_db)):
# #     blogs=db.query(models.Blog).all()
# #     return blogs

# @app.get('/blog/{id}', status_code=status.HTTP_200_OK,response_model=schemas.ShowBlog,tags=['blogs'])
# def show(id: int, db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id).first()

#     if not blog:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Blog with id {id} not found"
#         )

#     return blog


# @app.delete('/blog/{id}', status_code=status.HTTP_204_NO_CONTENT,tags=['blogs'])
# def delete(id: int, db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id)

#     if not blog.first():
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Blog with id {id} not found"
#         )

#     blog.delete(synchronize_session=False)
#     db.commit()
#     return Response(status_code=status.HTTP_204_NO_CONTENT)





# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# @app.post('/user',status_code=status.HTTP_201_CREATED,response_model=schemas.ShowUser,tags=['user'])

# def create_user(request: schemas.User, db: Session = Depends(get_db)):
#     # hashed_password = pwd_context.hash(request.password)
#     new_user = models.User(
#         username=request.username,
#         email=request.email,
#         password=Hash.bcrypt(request.password)
#     )
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user

# @app.get('/user/{id}',response_model=schemas.ShowUser,tags=['user'])
# def get_user(id:int,db: Session = Depends(get_db)):
#     user=db.query(models.User).filter(models.User.id == id).first()
#     if not user:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"USer with id {id} not found"
#         )
#     return user


# @app.get('/user',response_model=list[schemas.ShowUser],tags=['user'])
# def user_all(db: Session=Depends(get_db)):
#     users=db.query(models.User).all()
#     return users

# @app.delete('/user/{id}',status_code=status.HTTP_204_NO_CONTENT,tags=['user'])
# def user_delete(id: int, db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.id == id)

#     if not user.first():
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"User with id {id} not found"
#         )

#     user.delete(synchronize_session=False)
#     db.commit()
#     return Response(status_code=status.HTTP_204_NO_CONTENT)

