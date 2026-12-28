import os
from dotenv import dotenv_values

defaults = dotenv_values("practical/22_defaults.env.example")
local = dotenv_values("practical/22_local.env.example")

defaults.update(local)
app_port = os.getenv("APP_PORT", defaults["APP_PORT"])

print(app_port)