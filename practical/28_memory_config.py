from io import StringIO
from dotenv import dotenv_values

text = "APP_NAME=test-app\nAPP_PORT=5000"

file_object = StringIO(text)

config = dotenv_values(stream=file_object)

print(config["APP_PORT"])