"""
Plugin discovery.
"""

import importlib
from pathlib import Path


def discover_plugins():

    plugins = {}

    plugin_dir = Path(__file__).parent

    for file in plugin_dir.glob("*.py"):
        if file.stem == "__init__":
            continue
        module = importlib.import_module(
            f"plots.{file.stem}"
        )

        plugins[
            module.PLOT_NAME
        ] = module

    return plugins