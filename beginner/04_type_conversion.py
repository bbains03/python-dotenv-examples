import os 
from dotenv import load_dotenv

load_dotenv()

app_port = int(os.getenv("APP_PORT", "8000"))

print(app_port)
print(type(app_port))


