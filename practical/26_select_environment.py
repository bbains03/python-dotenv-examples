import os
from dotenv import dotenv_values

app_env = os.getenv("APP_ENV", "development")

if app_env == "development":
    config_file = "practical/22_local.env.example"
elif app_env == "production":
    config_file = "practical/26_production.env.example"
else:
    raise ValueError("Unsupported environment")
config = dotenv_values(config_file)

print(app_env)

print(config["APP_PORT"])
print(config["DEBUG"])