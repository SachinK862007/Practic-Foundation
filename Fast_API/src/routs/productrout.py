from fastapi import APIRouter

productRout = APIRouter()


@productRout.get("/")
def getAllProducts():
    return ["Master SK"]


@productRout.post("/create")
def getAllProducts():
    return []