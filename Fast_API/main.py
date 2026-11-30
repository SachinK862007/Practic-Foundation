from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome Master SK"} //this will be displayed when the fastapi gets hosted 