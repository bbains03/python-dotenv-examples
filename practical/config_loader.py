from dotenv import dotenv_values

def load_config():
    defaults = dotenv_values("practical/22_defaults.env.example")
    local = dotenv_values("practical/22_local.env.example")

    defaults.update(local)

    return defaults