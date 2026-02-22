from fastapi import APIRouter
router = APIRouter()
@router.get("/router1")
async def router1():
    return {"message": "Salom"}

@router.post("/router1")
async def router1_post():
    return {"message": "Post metod"}