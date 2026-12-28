import os 
from dotenv import load_dotenv 

load_dotenv()

demo_key = os.getenv("DEMO_API_KEY")
if not demo_key:
    raise ValueError("Missing key")

print("API key configured")
    

