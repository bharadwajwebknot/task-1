from typing import Dict
from uuid import uuid4

#test for uat
class UserService:
    """
    Simple in-memory user database service
    """

    def __init__(self):
        self.users: Dict[str, dict] = {}

    def create_user(self, data: dict) -> dict:
        if "name" not in data or "email" not in data:
            raise ValueError("Missing required fields: name and email")

        user_id = str(uuid4())

        user = {
            "id": user_id,
            "name": data["name"],
            "email": data["email"]
        }

        self.users[user_id] = user
        return user

    def get_user(self, user_id: str) -> dict:
        if user_id not in self.users:
            raise KeyError("User not found")

        return self.users[user_id]