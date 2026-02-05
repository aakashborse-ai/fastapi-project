from fastapi import APIRouter,Depends,status,HTTPException,Response
from .. import schemas,models,database,oaut2
from sqlalchemy.orm import Session
from typing import List
from .. repository import blog

router=APIRouter(
    prefix="/blog",
    tags=['blogs']
)

get_db=database.get_db



@router.get('/',response_model=list[schemas.ShowBlog])
def all(db: Session=Depends(get_db),current_user:schemas.User =Depends(oaut2.get_current_user)):
    # blogs=db.query(models.Blog).all()
    # return blogs\
    return blog.get_all(db)

@router.post('/',status_code=status.HTTP_201_CREATED)
def create(request: schemas.Blog,db: Session=Depends(get_db),current_user:schemas.User =Depends(oaut2.get_current_user)):
    # new_blog=models.Blog(title=blog.title, body=blog.body,  user_id=1, author="default author")
    # db.add(new_blog)   
    # db.commit()
    # db.refresh(new_blog)
    # return new_blog
    return blog.create(request,db)

@router.put('/{id}', status_code=status.HTTP_202_ACCEPTED,)
def update_blog(id: int, request: schemas.Blog, db: Session = Depends(get_db),current_user:schemas.User =Depends(oaut2.get_current_user)):
    # existing_blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    # if not existing_blog:
    #     raise HTTPException(
    #         status_code=status.HTTP_404_NOT_FOUND,
    #         detail=f"Blog with id {id} not found"
    #     )

    # # Update fields
    # existing_blog.title = blog.title
    # existing_blog.body = blog.content

    # db.commit()
    # db.refresh(existing_blog)  # Refresh to get the updated object
    # return existing_blog
    return blog.update(id,request,db)



@router.get('/{id}', status_code=status.HTTP_200_OK,response_model=schemas.ShowBlog)
def show(id: int, db: Session = Depends(get_db),current_user:schemas.User =Depends(oaut2.get_current_user)):
    # blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    # if not blog:
    #     raise HTTPException(
    #         status_code=status.HTTP_404_NOT_FOUND,
    #         detail=f"Blog with id {id} not found"
    #     )

    # return blog

    return blog.show(id,db)


@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
def delete(id: int, db: Session = Depends(get_db),current_user:schemas.User =Depends(oaut2.get_current_user)):
    # blog = db.query(models.Blog).filter(models.Blog.id == id)

    # if not blog.first():
    #     raise HTTPException(
    #         status_code=status.HTTP_404_NOT_FOUND,
    #         detail=f"Blog with id {id} not found"
    #     )

    # blog.delete(synchronize_session=False)
    # db.commit()
    # return Response(status_code=status.HTTP_204_NO_CONTENT)
    return blog.destroy(id,db)