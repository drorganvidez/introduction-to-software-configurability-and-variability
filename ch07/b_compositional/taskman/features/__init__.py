"""Each module in this package implements one feature.

The product has the features whose modules are here.
compose.py adds or removes them when it builds the product.
"""
import importlib
import pkgutil


def install_all(service, conf):
    names = [m.name for m in pkgutil.iter_modules(__path__)]
    if names and conf["persistence"] == "memory":
        raise ValueError("notifications need to be saved to disk")
    for name in names:
        module = importlib.import_module(f"{__name__}.{name}")
        module.install(service)
    return names
