from fastapi import FastAPI, HTTPException
from user_service import UserService

#test for uat
app = FastAPI()

user_service = UserService()


@app.post("/users")
def create_user(payload: dict):
    """
    Create a new user
    """
    try:
        user = user_service.create_user(payload)
        return {"status": "success", "data": user}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/users/{user_id}")
def get_user(user_id: str):
    """
    Get user by ID
    """
    try:
        user = user_service.get_user(user_id)
        return {"status": "success", "data": user}
    except KeyError:
        raise HTTPException(status_code=404, detail="User not found")