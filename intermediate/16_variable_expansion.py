import os 
from dotenv import load_dotenv

load_dotenv()

api_base_url = os.getenv("API_BASE_URL")

print(api_base_url)

