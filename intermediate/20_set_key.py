from dotenv import set_key, get_key

set_key(".env.generated", "APP_REGION", "local")

app_region = get_key(".env.generated", "APP_REGION")

print(app_region)

