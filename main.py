from ai import gen_res
from fastapi import FastAPI
from prompt import SYSTEM_PROM
from pydantic import BaseModel
from typing import List
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from fastapi.staticfiles import StaticFiles

app = FastAPI()
templates=Jinja2Templates(directory="templates")

app.mount("/static",StaticFiles(directory="static"),name="static")
class CuisineIn(BaseModel):
    cuisine: str

#Out
class Menu(BaseModel):
    name:str
    price: str
    ingredients: List[str]

class ResturantOut(BaseModel):
    cuisine: str
    res_name: str
    menu: List[Menu]

#frontend1
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request":request}
    )

#backend
@app.post("/menu",response_model=ResturantOut)
def resturant(type: CuisineIn):
    result= gen_res(
        cuisine=type.cuisine,
        prompt_temp=SYSTEM_PROM
    )
    return result.model_dump()
