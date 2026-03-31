import { createStore } from "/js/AlpineStore.js";


function ensureBrowserModelDefaults(config) {
  if (!config.browser_model) config.browser_model = {};
  if (config.browser_model.ctx_length === undefined || config.browser_model.ctx_length === null) {
    config.browser_model.ctx_length = 128000;
  }
  if (config.browser_model.vision === undefined || config.browser_model.vision === null) {
    config.browser_model.vision = true;
  }
  if (config.browser_model.rl_requests === undefined || config.browser_model.rl_requests === null) {
    config.browser_model.rl_requests = 0;
  }
  if (config.browser_model.rl_input === undefined || config.browser_model.rl_input === null) {
    config.browser_model.rl_input = 0;
  }
  if (config.browser_model.rl_output === undefined || config.browser_model.rl_output === null) {
    config.browser_model.rl_output = 0;
  }
  if (!config.browser_model.kwargs) config.browser_model.kwargs = {};
}


export const store = createStore("browserModelOverrideConfig", {
  kwargsText: "",

  ensureDefaults(config) {
    ensureBrowserModelDefaults(config);
  },

  syncKwargsFromConfig(config) {
    ensureBrowserModelDefaults(config);
    this.kwargsText = JSON.stringify(config.browser_model.kwargs || {}, null, 2);
  },

  syncKwargsToConfig(config) {
    try {
      ensureBrowserModelDefaults(config);
      const parsed = this.kwargsText.trim() ? JSON.parse(this.kwargsText) : {};
      if (!parsed || Array.isArray(parsed) || typeof parsed !== "object") {
        throw new Error("Additional parameters must be a JSON object.");
      }
      config.browser_model.kwargs = parsed;
      return true;
    } catch (error) {
      globalThis.toastFrontendError?.(
        error?.message || "Additional parameters must be a JSON object.",
        "Browser Model Override"
      );
      return false;
    }
  },
});
