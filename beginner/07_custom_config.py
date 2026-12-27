import os
from dotenv import load_dotenv

load_dotenv("beginner/07_custom_config.env.example")

app_name = os.getenv("APP_NAME")
print(app_name)