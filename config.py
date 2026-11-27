
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "change-this-secret-key")
    
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:abhi@localhost:5432/xyz_hospital"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
