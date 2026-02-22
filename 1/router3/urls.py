from fastapi import APIRouter
router = APIRouter()
@router.get("/router3")
async def router3():
    return {"message": "Salom Router 3"}
async def router3_post():
    return {"message": "Post metod Router 3"}