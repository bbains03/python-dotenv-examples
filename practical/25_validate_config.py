from config_loader import load_config

config = load_config()

required_keys = ["APP_NAME", "APP_PORT", "DEBUG",]

for key in required_keys:
    value = config.get(key)
    if not value:
        raise ValueError(f"{key} is missing or empty")

print("Configuration verified")






