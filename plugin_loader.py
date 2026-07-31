import importlib
import os

loaded_plugins = []


def load_plugins(register):
    plugin_dir = "plugins"

    for file in os.listdir(plugin_dir):

        if file.endswith(".py") and file != "__init__.py":

            name = file[:-3]

            try:
                module = importlib.import_module(f"plugins.{name}")

                loaded_plugins.append(module)

                register(module.COMMAND, module.run, module.DESCRIPTION)

                print(f" ✓ {name}")

            except Exception as e:
                print(f"Failed to load plugin {name}: {e}")


def list_plugins(args=None):
    print("\nInstalled plugins")
    print("-" * 40)

    for plugin in loaded_plugins:
        text = f"{plugin.COMMAND:12} " f"{plugin.VERSION:5} " f"{plugin.DESCRIPTION}"
        print(text)


def plugin_count():
    return len(loaded_plugins)
