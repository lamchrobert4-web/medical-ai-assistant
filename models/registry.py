import os
import importlib

# IGNORE = {
    # "__init__",
    # "registry",
    # "volume",
    # "preprocess",
    # "localisation",
    # "fracture_old",
    # "registration",
    # "compare"
    # "fracture_v1",
    # "brain_ct",
    # "chest_ct"
    # }

IGNORE = {
    "__init__",
    "registry",
    "volume",
    "preprocess",
    "localisation",
    "registration",
    "compare"
}

def load_models():

    models = {}

    folder = os.path.dirname(__file__)

    for filename in sorted(os.listdir(folder)):

        if not filename.endswith(".py"):
            continue

        name = filename[:-3]

        if name in IGNORE:
            continue

        try:

            module = importlib.import_module(
                f"models.{name}"
            )

            if hasattr(module, "analyse"):

                models[name] = module

                print(
                    "Loaded model:",
                    name
                )

        except Exception as e:

            print(
                "Failed:",
                name,
                e
            )

    return models
