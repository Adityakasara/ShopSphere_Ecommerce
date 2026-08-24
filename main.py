from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from database import engine, Base, SessionLocal
from models.user import Role
from routers import auth, users, products, categories, cart, orders, wishlist, reviews, admin
from config import settings
import os
import logging

# Initialize Logging
logging.basicConfig(
    level=logging.INFO if settings.ENV == "prod" else logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("shopsphere")
logger.info("Initializing ShopSphere e-commerce service in %s mode...", settings.ENV)

# Enforce secure configuration in production
DEFAULT_SECRET_KEY = "9a4f2c8d3b7a1e5f8c6b4d2e1a3f5c7b9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a"
if settings.ENV == "prod" and settings.SECRET_KEY == DEFAULT_SECRET_KEY:
    raise ValueError("CRITICAL SECURITY ERROR: Cannot run in production ('ENV=prod') using default/fallback SECRET_KEY!")

# Create DB tables
Base.metadata.create_all(bind=engine)

# Seed roles
db = SessionLocal()
try:
    for role_name in ["ROLE_CUSTOMER", "ROLE_ADMIN"]:
        if not db.query(Role).filter(Role.name == role_name).first():
            role = Role(name=role_name)
            db.add(role)
    db.commit()
finally:
    db.close()

app = FastAPI(
    title="ShopSphere - E-Commerce Backend System",
    description="Enterprise-grade Python Full-Stack E-Commerce API built with FastAPI and SQLAlchemy",
    version="1.0.0"
)

# CORS middleware
origins = [origin.strip() for origin in settings.CORS_ORIGINS.split(",")] if settings.CORS_ORIGINS else ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Exception handlers
@app.exception_handler(SQLAlchemyError)
def sqlalchemy_exception_handler(request: Request, exc: SQLAlchemyError):
    logger.error("Database integrity or operational error: %s", str(exc), exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "A database error occurred. Please try again later."}
    )

@app.exception_handler(Exception)
def general_exception_handler(request: Request, exc: Exception):
    logger.error("Unhandled system exception: %s", str(exc), exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "An internal server error occurred."}
    )

# Include API routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)
app.include_router(categories.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(wishlist.router)
app.include_router(reviews.router)
app.include_router(admin.router)

# Mount static files
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")
if os.path.exists("static/css"):
    app.mount("/css", StaticFiles(directory="static/css"), name="css")
if os.path.exists("static/js"):
    app.mount("/js", StaticFiles(directory="static/js"), name="js")

@app.get("/")
def read_root():
    return FileResponse("static/index.html")


