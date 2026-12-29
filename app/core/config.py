import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "Vendor Management API")
APP_ENV = os.getenv("APP_ENV", "development")

DATABASE_URL = os.getenv("DATABASE_URL","postgresql+psycopg://neondb_owner:npg_bHPrxC5jWgF9@ep-super-surf-bs7ypkuq-pooler.c-7.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing in .env file")