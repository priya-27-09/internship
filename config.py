import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME")
DEBUG = os.getenv("DEBUG")
COLLEGE_NAME = os.getenv("COLLEGE_NAME")
DEPARTMENT = os.getenv("DEPARTMENT")