import os
from dotenv import load_dotenv

load_dotenv()

app_region = os.getenv("APP_REGION")

if app_region is None:
    raise ValueError("APP_REGION is required")

print(app_region)

