# src/utils/utils.py
import torch
import numpy as np
import random
import os


def set_seed(seed=42):
    """
    Sets all seeds and forces deterministic behavior across 
    Python, NumPy, and PyTorch (CPU & GPU).
    """
    # 1. Basic Python and Library Seeds
    random.seed(seed)
    np.random.seed(seed)
    os.environ['PYTHONHASHSEED'] = str(seed)
    
    # 2. PyTorch CPU & GPU Seeds
    torch.manual_seed(seed)
    torch.cuda.manual_seed(seed)
    torch.cuda.manual_seed_all(seed) # For multi-GPU setups
    
    # 3. CUDA Determinism (Crucial for consistent results)
    # Forces CUDA to use slower, deterministic algorithms
    torch.backends.cudnn.deterministic = True
    # Disables the auto-tuner that selects the fastest (often non-deterministic) algorithms
    torch.backends.cudnn.benchmark = False
    
    # 4. Optional: Set internal PyTorch algorithms to deterministic mode
    # Note: Some operations might throw an error if no deterministic version exists
    # torch.use_deterministic_algorithms(True) 
    
    print(f"Deterministic mode enabled (Seed: {seed})")