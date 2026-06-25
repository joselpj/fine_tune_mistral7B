import os
from pathlib import Path


def get_project_root():
    """
    Returns the root path of the project by walking up from this file
    until a directory containing both 'config' and 'src' folders is found.
    """
    current = Path(__file__).resolve()

    for parent in current.parents:
        if (parent / "config").exists() and (parent / "src").exists():
            return parent

    raise RuntimeError(
        "Could not find the project root. "
        "Make sure the 'config' and 'src' folders are present."
    )