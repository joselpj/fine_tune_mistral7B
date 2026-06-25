#!/bin/bash

# Create directories
mkdir -p config
mkdir -p data/raw
mkdir -p data/processed
mkdir -p notebooks
mkdir -p src/{data_processing,evaluate,predict,train,utils}
mkdir -p scripts/slurm
mkdir -p tests

# Core files
touch README.md .gitignore requirements.txt

# Configs
touch config/config.yaml

# Source files
touch src/data_processing/{load_data.py,preprocess.py}
touch src/predict/predict.py
touch src/train/{model.py,train.py}
touch src/evaluate/evaluate.py
touch src/utils/{logging.py,seed.py,config_loader.py,paths.py}

# Scripts
touch scripts/{train.py,evaluate.py,predict.py}
touch scripts/slurm/{train.slurm,multi_gpu.slurm}



# Python package init
touch src/__init__.py

# Track empty directories
find . -type d -empty -exec touch {}/.gitkeep \;

echo "Project scaffold created successfully."
