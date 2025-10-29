from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool]

@app.get("/blog")
def index(limit=100, published: bool = True, sort:Optional[str]=None):
    if published:
        return {"data": f"{limit} published blog list from db"}
    else:
        return {"data": f"{limit} blog list from db"}

@app.get('/blog/unpublished')
def unpublished():
    return {'data': 'All unpublished'}

@app.get("/blog/{id}")
def show(id:int):
    # fetch blog with id = id
    return {"data": id}

@app.get("/blog/{id}/comments")
def comments(id, limit=10):
    #fetch comments in the blog with id=id
    return {"data":{'comments':1}}

@app.post('/blog')
def create_blog(blog: Blog):
    import pdb
    pdb.set_trace()
    return {"data": f"Blog is created as {blog.title}"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=9000)
