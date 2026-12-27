import os 
from dotenv import load_dotenv

load_dotenv(override=True)

app_name = os.getenv("APP_NAME")
print(app_name)

