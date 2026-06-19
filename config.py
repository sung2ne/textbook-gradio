import os
from dotenv import load_dotenv

ENV = os.getenv("APP_ENV", "development")

if ENV == "production":
    load_dotenv(".env.production")
elif ENV == "development":
    load_dotenv(".env.development")
else:
    load_dotenv(".env")

# 설정값 접근
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
