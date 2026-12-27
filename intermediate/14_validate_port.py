import os
from dotenv import load_dotenv

load_dotenv()

app_port = int(os.getenv("APP_PORT", "8000"))

if app_port < 1 or app_port > 65535:
    raise ValueError("APP_PORT must be between 1 and 65535")

print(app_port)


