"""
GPT implementation. 

Differences from nanogpt and nanochat: 
- Positional Embeddings vs RoPE
- QK Normalization 
- ReLU2 
- RMSNorm parameter free
- adaptive weight norm
- Flash Attention integration.
"""

from dataclasses import dataclass
import torch
import torch.nn as nn
import torch.nn.functional as F
from nanogpt.common import POS_EMB_TYPE

@dataclass 
class GPTConfig:
    block_size: int = 2048
    vocab_size: int = 32678
    n_layers: int = 12
    n_head: int = 6
    n_kv_head: int = -1 # number of kv heads for GQA TODO 
    n_embed: int = 768
    window_pattern: str = "" # TODO learn what this does
    positional_embedding_type: POS_EMB_TYPE = "RoPE"
    norm_type: NORM_TYPE = "RMSNorm"

class GPT(nn.Module):
    def __init__(self, config: GPTConfig):
        super().__init__()
        self.config = config