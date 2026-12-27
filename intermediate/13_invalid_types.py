import os
from dotenv import load_dotenv

load_dotenv()

try:
    app_port = int(os.getenv("APP_PORT", "8000"))
    print(app_port)
except ValueError:
    print("APP_PORT must be a valid integer")


