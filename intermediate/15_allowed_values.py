import os
from dotenv import load_dotenv

load_dotenv()

app_env = os.getenv("APP_ENV", "development")

allowed_environments = ["development", "testing", "production"]

if app_env not in allowed_environments: 
    raise ValueError("Doesn't exist")

print(app_env)

