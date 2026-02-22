from fastapi import APIRouter
router2 = APIRouter()
@router2.get("/router2")
async def read_router2():
   return {"Hello": "Router 2"}

@router2.post("/router2")
async def create_router2():
    return {"Hello": "Router 2 created"}
