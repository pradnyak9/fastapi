from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
app1 = FastAPI()

@app1.get("/")
def read_root():
    return {"Hello": "World, Pradnya"}