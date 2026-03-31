import models
from helpers import plugins


PLUGIN_NAME = "browser_model_override"
CONFIG_PATH = "usr/plugins/browser_model_override/config.json"
build_model_config = None
build_browser_model_from_config = None


def get_config(agent=None) -> dict:
    return plugins.get_plugin_config(PLUGIN_NAME, agent=agent) or {}


def get_browser_model_section(agent=None) -> dict:
    cfg = get_config(agent)
    return cfg.get("browser_model", {})


def validate_browser_model_config(cfg: dict) -> None:
    if not (cfg.get("provider") or "").strip():
        raise ValueError(
            "Browser model override plugin is enabled but browser_model.provider is not configured. "
            f"Edit {CONFIG_PATH}."
        )
    if not (cfg.get("name") or "").strip():
        raise ValueError(
            "Browser model override plugin is enabled but browser_model.name is not configured. "
            f"Edit {CONFIG_PATH}."
        )
    kwargs = cfg.get("kwargs", {})
    if kwargs is None:
        cfg["kwargs"] = {}
    elif not isinstance(kwargs, dict):
        raise ValueError(
            "Browser model override plugin browser_model.kwargs must be a JSON object. "
            f"Edit {CONFIG_PATH}."
        )


def build_browser_model(agent=None):
    global build_model_config
    global build_browser_model_from_config

    if build_model_config is None:
        from plugins._model_config.helpers.model_config import build_model_config as _build_model_config

        build_model_config = _build_model_config

    if build_browser_model_from_config is None:
        from plugins._browser_agent.helpers.browser_llm import (
            build_browser_model_from_config as _build_browser_model_from_config,
        )

        build_browser_model_from_config = _build_browser_model_from_config

    cfg = get_browser_model_section(agent)
    validate_browser_model_config(cfg)
    model_config = build_model_config(cfg, models.ModelType.CHAT)
    return build_browser_model_from_config(model_config)
