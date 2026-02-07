import os
from typing import Literal

SPLIT_TYPE = Literal["train", "val", "test"] 
POS_EMB_TYPE = Literal["sinusodial", "fourier", "learned", "rope"]


def get_base_dir():
    if os.environ.get("NANOCHET_BASE_DIR"):
        nanochat_dir = os.environ.get("NANOCHAT_BASE_DIR")
    else:
        home_dir = os.path.expanduser("~")
        cache_dir = os.path.join(home_dir, ".cache")
        nanochat_dir = os.path.join(cache_dir, "nanochat")
    os.makedirs(nanochat_dir, exist_ok=True)
    return nanochat_dir