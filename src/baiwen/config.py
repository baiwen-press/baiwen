"""
Baiwen Configuration Loader
Parses baiwen.toml configuration files for book projects.
"""

import os
from typing import Dict, Any

DEFAULT_CONFIG = {
    "title": "無標題古籍",
    "layout": "vertical-rl",
    "language": "zh-Hant",
    "text": "./transcriptions/main.txt",
    "output": "./builds/output.epub",
}

def load_config(config_or_dir_path: str = ".") -> Dict[str, Any]:
    """
    Load configuration from baiwen.toml or specified file path.
    """
    config = DEFAULT_CONFIG.copy()

    if os.path.isdir(config_or_dir_path):
        target_path = os.path.join(config_or_dir_path, "baiwen.toml")
    else:
        target_path = config_or_dir_path

    if os.path.isfile(target_path):
        with open(target_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, val = line.split("=", 1)
                    key = key.strip()
                    val = val.strip().strip('"').strip("'")
                    config[key] = val

        # If relative paths exist for text/output, resolve relative to the config file's directory
        base_dir = os.path.dirname(os.path.abspath(target_path))
        if "text" in config and not os.path.isabs(config["text"]):
            config["text"] = os.path.normpath(os.path.join(base_dir, config["text"]))
        if "output" in config and not os.path.isabs(config["output"]):
            config["output"] = os.path.normpath(os.path.join(base_dir, config["output"]))

    return config
