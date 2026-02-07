# Nanochat-alpha 

This is a personal re-implementation of nanochat with some more configurability using Hydra, different distributed training settings, 
and some reasoning APIs. The goal is to eventually cover some augmented generation too (RAG), add some more RLHF variants and so on. 

## Development Log 

### `v0.0.0`: Base Nanochat
* [X] Write the dataset module to download parquet shards from FineWeb-100B
* [ ] Write a tokenizer module that trains a BPE tokenizer (additionally support using the default tiktoken tokenizer)
* [ ] Write the core GPT classes without additional functionality 
* [ ] Write a pre-training loop on the FineWeb dataset
* [ ] Add optimizations, distributed training, etc. 
* [ ] Add additional functionality (RoPE Embeddings, Flash Attention)
* [ ] Write the SFT post-training loops 
* [ ] Write report scripts, eval scripts, RLHF
* [ ] Write Inference modules and Serving, KV Caching with prefill and decode
* [ ] Write an RLHF Loop to allow for alignment-based training
* [ ] Write a scaling law script 
* [ ] Add a UI for serving as a chatbot