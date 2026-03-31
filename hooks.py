import json

from helpers import files, plugins
from helpers import yaml as yaml_helper


PLUGIN_NAME = "browser_model_override"


def install():
    plugin_dir = plugins.find_plugin_dir(PLUGIN_NAME)
    if not plugin_dir:
        raise FileNotFoundError(f"Plugin '{PLUGIN_NAME}' not found")

    config_path = files.get_abs_path(plugin_dir, plugins.CONFIG_FILE_NAME)
    if files.exists(config_path):
        return

    default_config_path = files.get_abs_path(
        plugin_dir, plugins.CONFIG_DEFAULT_FILE_NAME
    )
    if not files.exists(default_config_path):
        raise FileNotFoundError(
            f"Default config not found for plugin '{PLUGIN_NAME}'"
        )

    default_config = yaml_helper.loads(files.read_file(default_config_path)) or {}
    files.write_file(config_path, json.dumps(default_config, indent=2))
