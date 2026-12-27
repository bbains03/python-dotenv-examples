from dotenv import load_dotenv

env_load = load_dotenv(".env")
print(env_load)

missing_load = load_dotenv("missing.env")
print(missing_load)