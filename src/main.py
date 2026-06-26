# src/main.py

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

#from src.data_processing import run_data_processing
#from src.predict import run_prediction
from src.train.trainer import run_training

from src.utils.config_loader import load_config
from src.utils.logging import get_logger

logger = get_logger(__name__)



def data_processing(config_path=None):
    """
    Main entry point for the ETL (Extract, Transform, Load) pipeline.
    Triggered by ``scripts/data_processing.py``.

    Parameters
    ----------
    config_path : str or None
        Path to the YAML config file (default: ``config/config.yaml``).
    """

    config = load_config(config_path)
    run_data_processing(config)
    logger.info("ETL pipeline completed successfully.")


def predict(config_path=None):
    """
    Main entry point for running inference on the test sets and
    saving predictions + evaluation metrics.
    Triggered by ``scripts/predict.py``.

    Parameters
    ----------
    config_path : str or None
        Path to the YAML config file (default: ``config/config.yaml``).
    """
    

    config = load_config(config_path)
    run_prediction(config)
    logger.info("Prediction pipeline completed successfully.")


def train(config_path=None):
    """
    Main entry point for split creation + model training.
    Triggered by ``scripts/train.py``.

    Parameters
    ----------
    config_path : str or None
        Path to the YAML config file (default: ``config/config.yaml``).
    """

    config = load_config(config_path)
    run_training(config)
    logger.info("Training pipeline completed successfully.")

