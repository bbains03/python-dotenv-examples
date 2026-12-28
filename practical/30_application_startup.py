import os
from dotenv import load_dotenv

load_dotenv()

app_name = os.getenv("APP_NAME")
raw_port = os.getenv("APP_PORT")
demo_key = os.getenv("DEMO_API_KEY")

if not app_name or not raw_port or not demo_key:
    raise ValueError("variable missing or empty")

app_port = int(raw_port)

if app_port < 1 or app_port > 65535:
    raise ValueError("Not in the applicable range")

print(f"{app_name} ready on port {app_port}")
print("API key configured")

