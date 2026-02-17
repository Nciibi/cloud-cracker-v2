import importlib
import pkgutil


class PluginLoader:

    def __init__(self):
        self.plugins = {}

    def load_plugins_from(self, package):

        loaded = {}

        for _, name, _ in pkgutil.iter_modules(package.__path__):

            module = importlib.import_module(f"{package.__name__}.{name}")

            if hasattr(module, "run"):
                loaded[name] = module.run

        return loaded

