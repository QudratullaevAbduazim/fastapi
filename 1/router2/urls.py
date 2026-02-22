from fastapi import APIRouter
router = APIRouter()
@router.get("/router2")
async def router2():
    return {"message": "Router 2 page"}

@router.post("/router2")
async def router2_post():
    return {"message": "Router 2 post method"}
