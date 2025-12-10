from fastapi import APIRouter, HTTPException
from services.account_service import UserService
from requests.login_request import LoginRequest
from requests.register_request import RegisterRequest
from responses.user_response import UserResponse

router = APIRouter(prefix="/account", tags=["Account Service"])
service = UserService()


@router.post("/register")
def register_user(request: RegisterRequest):
    user = service.register(
        name=request.name,
        surname=request.surname,
        username=request.username,
        password=request.password,
        gender=request.gender
    )

    if not user:
        raise HTTPException(status_code=400, detail="This username is already taken.")

    return {
        "success": True,
        "message": "Registration successful.",
        "user": UserResponse.from_user(user)
    }


@router.post("/login")
def login_user(request: LoginRequest):
    user = service.login(
        username=request.username,
        password=request.password
    )

    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password.")

    return {
        "success": True,
        "message": "Login successful.",
        "currentUser": UserResponse.from_user(user)
    }


@router.get("/user/{userid}")
def get_user(userid: int):
    user = service.get_user_by_id(userid)

    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    return UserResponse.from_user(user)
