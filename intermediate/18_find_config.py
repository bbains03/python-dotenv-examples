from dotenv import find_dotenv, load_dotenv
import os

env_path = find_dotenv()

print(env_path)

load_dotenv(env_path)

app_name = os.getenv("APP_NAME")

print(app_name)