import yaml


def load_config(env="qa"):

    with open(
        f"config/{env}.yaml",
        "r",
        encoding="utf-8"
    ) as file:

        return yaml.safe_load(file)