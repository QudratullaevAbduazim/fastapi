from fastapi import FastAPI
from router1.urls import router as router1
from router2.urls import router as router2
from router3.urls import router as router3
app = FastAPI()

@app.get("/")
async def home():
    return {"message": "Home page"}



app.include_router(router1, prefix="/router1")
app.include_router(router2, prefix="/router2")
app.include_router(router3, prefix="/router3")

