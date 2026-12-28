from dotenv import set_key, unset_key, dotenv_values

set_key(".env.generated", "APP_REGION", "local")
set_key(".env.generated", "APP_NAME", "generated-app")

app_region = unset_key(".env.generated", "APP_REGION")

config = dotenv_values(".env.generated")

print(config["APP_NAME"])
print("APP_REGION" in config)


