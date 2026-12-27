from dotenv import dotenv_values
import os

config = dotenv_values(".env")

app_name = os.getenv("APP_NAME")

print(app_name)
print(config["APP_NAME"])
