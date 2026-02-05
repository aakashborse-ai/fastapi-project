from sqlalchemy.orm import Session
from .. import models,schemas
from fastapi import HTTPException,status,Response

def get_all(db: Session):
    blogs=db.query(models.Blog).all()
    return blogs


def create(request:schemas.Blog,db : Session):
    new_blog=models.Blog(title=request.title, body=request.body,  user_id=1, author="default author")
    db.add(new_blog)   
    db.commit()
    db.refresh(new_blog)
    return new_blog


def destroy(id:int,db:Session):
    blog = db.query(models.Blog).filter(models.Blog.id == id)

    if not blog.first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {id} not found"
        )

    blog.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)



def update(id:int,request:schemas.Blog,db:Session):

    existing_blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    if not existing_blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {id} not found"
        )

    # Update fields
    existing_blog.title = request.title
    existing_blog.body = request.content

    db.commit()
    db.refresh(existing_blog)  # Refresh to get the updated object
    return existing_blog



def show(id:int,db:Session):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {id} not found"
        )

    return blog