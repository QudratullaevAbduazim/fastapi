from fastapi import FastAPI
from router1.urls import router1
from router2.urls import router2
from router3.urls import router3
app = FastAPI()
@app.get("/")
async def read_root():
    return {"Hello": "Home page"}


app.include_router(router1, prefix="/router1")
app.include_router(router2, prefix="/router2")
app.include_router(router3, prefix="/router3")