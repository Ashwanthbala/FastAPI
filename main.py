from fastapi import FastAPI
from fastapi.params import Body
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

@app.get("/")
async def root():
    return {"message": "Hello, World!"}

@app.post("/createposts")
def create_posts(post: Post):
    print(post.published)
    return {"data": "new post created"}
