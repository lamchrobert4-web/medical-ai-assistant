import importlib
import os

loaded_plugins = []


def load_plugins(register):
    plugin_dir = "plugins"

    for file in os.listdir(plugin_dir):
        if file.endswith(".py") and file != "__init__.py":

            name = file[:-3]
            module = importlib.import_module(f"plugins.{name}")

            loaded_plugins.append(module)

            register(module.COMMAND, module.run, module.DESCRIPTION)

            print(f"Loaded plugin: {name}")


def list_plugins():
    print("\nInstalled plugins")
    print("-" * 40)

    for plugin in loaded_plugins:
        print(f"{plugin.COMMAND:12} {plugin.VERSION:5} {plugin.DESCRIPTION}")
