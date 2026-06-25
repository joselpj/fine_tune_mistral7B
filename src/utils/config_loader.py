import os
import yaml
from pathlib import Path
from .paths import get_project_root


def load_config(config_path=None):
    """
    Load the YAML configuration file and inject the project root.

    Parameters
    ----------
    config_path : str or None
        Path to the YAML config file.  Can be absolute or relative to CWD.
        If None, defaults to ``<project_root>/config/config.yaml``.

    Returns
    -------
    dict
        Parsed configuration with an additional ``PROJECT_ROOT`` key
        (a ``pathlib.Path`` pointing to the project root directory).
    """
    root = get_project_root()

    if config_path is None:
        resolved = os.path.join(root, "config", "config.yaml")
    else:
        resolved = os.path.abspath(config_path)

    if not os.path.isfile(resolved):
        raise FileNotFoundError(f"Config file not found: {resolved}")

    with open(resolved, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    cfg["PROJECT_ROOT"] = root
    return cfg