import os
import json
from pyexpat import model
import time

import torch

from src.utils.logging import get_logger
#from src.utils.paths import build_data_path, build_models_path
from src.utils.seed import set_seed


from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig 
from datasets import load_dataset 
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training 
from trl import SFTTrainer 

logger = get_logger(__name__)


def train_llm(config):
    """
    Train a large language model (LLM) based on the provided configuration.

    Parameters
    ----------
    config : dict
        Configuration dictionary loaded from the YAML config file.
    """
    # Load model ID from config
    model_id = config["model_name"]

    # Load tokenizer 
    tokenizer = AutoTokenizer.from_pretrained(model_id) 
    tokenizer.pad_token = tokenizer.eos_token 

    # Configure quantization for QLoRA if desired (for efficiency) 
    bnb_config = BitsAndBytesConfig(     
                  load_in_4bit=True,     
                  bnb_4bit_quant_type="nf4",     
                  bnb_4bit_compute_dtype=torch.bfloat16,  
                  bnb_4bit_use_double_quant=True, )  

    # Load model with quantization 
    model = AutoModelForCausalLM.from_pretrained(
               model_id,     
               quantization_config=bnb_config,     
               device_map="auto" ) 

    # Prepare model for k-bit training (essential for QLoRA) 
    model = prepare_model_for_kbit_training(model)

    # Define LoRA configuration
    lora_config = LoraConfig(r=16,lora_alpha=32,
            target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"], 
            lora_dropout=0.05, bias="none", task_type="CAUSAL_LM" )  # Apply LoRA to the base model 

    model = get_peft_model(model, lora_config) 
    model.print_trainable_parameters()

    prompt = "User: What is your return policy?" 
    input_ids = tokenizer(prompt, return_tensors="pt").to("cuda") # Send to GPU  

    # Generate a response from the base model 
    with torch.no_grad():     
        output = model.generate(**input_ids, max_new_tokens=100) 
        print("Base Model Response:", tokenizer.decode(output[0], 
         skip_special_tokens=True)) 


# ===================================================
# Orchestration Functions
# ==================================================
def run_training(config):
    """
    Main entry point for split creation + model training.
    Triggered by ``scripts/train.py``.

    Parameters
    ----------
    config : dict
        Configuration dictionary loaded from the YAML config file.
    """

    # Set random seed for reproducibility
    seed = config.get("seed", 42)
    set_seed(seed)
    logger.info("Reproducibility enabled with seed=%s", seed)

    train_llm(config)


    # Training logic would go here (e.g., dataset preparation, training loop, etc.)
    logger.info("Training pipeline completed successfully.")