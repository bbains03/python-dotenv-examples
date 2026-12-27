from dotenv import get_key

app_name = get_key(".env", "APP_NAME")

app_port = get_key (".env", "APP_PORT")

print(app_name)

print(app_port)

