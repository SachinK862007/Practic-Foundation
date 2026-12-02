from fastapi import FastAPI

app = FastAPI(
    title = "My Fast API Course",
    description = "I am going to learn Fast API now it's one of the frame work of Python."
)

@app.get("/sk")
def home():
    return{
        "message" : "Welcome back Master SK"
    }


# CRUD APIs - products - JSOn file