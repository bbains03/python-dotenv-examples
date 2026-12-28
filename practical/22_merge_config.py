from dotenv import dotenv_values

defaults = dotenv_values("practical/22_defaults.env.example")
local = dotenv_values("practical/22_local.env.example")

defaults.update(local)


app_name = defaults["APP_NAME"]

app_port = defaults["APP_PORT"]

debug = defaults["DEBUG"]

print(app_name)

print(app_port)

print(debug)

