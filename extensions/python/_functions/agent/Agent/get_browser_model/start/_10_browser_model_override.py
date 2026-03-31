from helpers import plugins
from helpers.extension import Extension
from usr.plugins.browser_model_override.helpers.browser_model_config import (
    build_browser_model,
)


PLUGIN_NAME = "browser_model_override"


def is_plugin_enabled(agent) -> bool:
    enabled = plugins.get_enabled_plugins(agent)
    return PLUGIN_NAME in enabled


class BrowserModelOverride(Extension):
    def execute(self, data: dict, **kwargs):
        if not is_plugin_enabled(self.agent):
            return
        data["result"] = build_browser_model(self.agent)
