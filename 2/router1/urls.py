from fastapi import APIRouter
router1 = APIRouter()
@router1.get("/router1")
async def read_router1():
   return {"Hello": "Router 1"}

@router1.post("/router1")
async def create_router1():
    return {"Hello": "Router 1 created"}
