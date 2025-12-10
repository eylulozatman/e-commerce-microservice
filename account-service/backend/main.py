from fastapi import FastAPI
from controllers.account_controller import router as account_router
from database import init_database

app = FastAPI(
    title="Account Service API",
    description="User registration, login and profile operations.",
    version="1.0.0",
    docs_url="/swagger",       # Swagger UI
    redoc_url="/redoc"         # ReDoc UI
)

# Initialize DB
# init_database()

# Register routes
app.include_router(account_router)

@app.get("/")
def root():
    return {"message": "Account Service Running"}
