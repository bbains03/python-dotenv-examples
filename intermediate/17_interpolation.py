from dotenv import dotenv_values

expanded = dotenv_values(".env")
raw = dotenv_values(".env", interpolate=False)

print(expanded["API_BASE_URL"])
print(raw["API_BASE_URL"])


