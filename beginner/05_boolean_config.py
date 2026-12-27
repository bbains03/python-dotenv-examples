import os 
from dotenv import load_dotenv

load_dotenv()

raw_debug = os.getenv("DEBUG", "false")
debug_mode = raw_debug.lower() == "true"

print(debug_mode)

