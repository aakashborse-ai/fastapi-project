from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
import uvicorn

app = FastAPI()


@app.get("/blog")
def index(limit=10, published: bool = True,sort: Optional[str] = None):
    # return published
    if published:
        return {'data': f"All published blogs with limit {limit}"}
    else:
        return {'data': f"All blogs with limit {limit}"}

@app.get("/blog/unpublished")
def unpublished():
    return {'data': 'All unpublished blogs'}

@app.get("/blog/{id}")
def show(id: int):
    return {'data':  f"This is the about page for blog with ID {id}."}

@app.get("/blog/{id}/comments")
def comments(id: int):
    return {'data':  f"These are the comments for blog with ID {id}."}



class Blog(BaseModel):
    title: str
    content: str
    published: Optional[bool] = None


@app.post("/blog")
def create_blog(blog: Blog):
    return {'data': f"Blog created with title '{blog.title}' and content '{blog.content}'"}


# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="127.0.0.1", port=9000)