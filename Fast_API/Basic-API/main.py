from fastapi import FastAPI
from src.routs.productrout import productRout

app = FastAPI(
    title = "My Fast API Course",
    description = "I am going to learn Fast API now it's one of the frame work of Python."
)

@app.get("/sk")
def home():
    return{
        "message" : "Welcome back Master SK"
    }


app.include_router(productRout, prefix = "/products")
# CRUD APIs - products - JSON file