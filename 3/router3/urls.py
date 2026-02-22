from fastapi import APIRouter
router3 = APIRouter()
@router3.get("/router3")
async def read_router3():
   return {"Hello": "Router 3"}

@router3.post("/router3")
async def create_router3():
    return {"Hello": "Router 3 created"}
