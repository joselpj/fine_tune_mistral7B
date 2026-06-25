# scripts/train.py
import argparse
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from src.main import train

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Create splits and train detection + classification models."
    )
    parser.add_argument(
        "config",
        nargs="?",
        default="config/config.yaml",
        help="Path to config YAML file (default: config/config.yaml)",
    )
    args = parser.parse_args()
    train(config_path=args.config)