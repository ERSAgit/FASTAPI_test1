# touch main.py 
# uv venv .venv
# source .venv/Scripts/activate
# uv pip install "fastapi[all]"
# uvicorn main:app --reload

from fastapi import FastAPI
from typing import Union

app = FastAPI()

@app.get("/") #decorators
async def root():
    return {"message":"Primer API lista mi papa"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}