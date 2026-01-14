# Configuração da API LLM via HuggingFace Router + OpenAI

# ============= HUGGINGFACE TOKEN =============

# Obtenha seu token em: https://huggingface.co/settings/tokens
# Crie um token com permissão "Read"

HF_TOKEN = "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"

# ============= MODELOS DISPONÍVEIS =============

# Modelos LLaMA disponíveis no HuggingFace:
MODEL_LLAMA3 = "meta-llama/Meta-Llama-3-8B-Instruct"
MODEL_LLAMA31 = "meta-llama/Meta-Llama-3.1-8B-Instruct"

# Outros modelos populares:
MODEL_MISTRAL = "mistralai/Mistral-7B-Instruct-v0.2"
MODEL_GEMMA = "google/gemma-7b-it"

# ============= CONFIGURAÇÃO ATIVA =============

API_KEY = HF_TOKEN
MODEL = MODEL_LLAMA3

# ============= ENDPOINT =============

# HuggingFace Router com OpenAI-compatible API
BASE_URL = "https://router.huggingface.co/v1"

# ============= COMO USAR =============

"""
OPÇÃO 1: Usar este arquivo (simples)
-----------------------------------
from config_api import API_KEY, MODEL
llm = LLaMAGenerator(api_key=API_KEY, model=MODEL)


OPÇÃO 2: Variável de ambiente (mais seguro)
------------------------------------------
No terminal:
  export HF_TOKEN="seu_token_aqui"

No código:
  import os
  llm = LLaMAGenerator(api_key=os.environ["HF_TOKEN"], model=MODEL)


OPÇÃO 3: Direto no código (para testes)
---------------------------------------
llm = LLaMAGenerator(
    api_key="hf_xxx",
    model="meta-llama/Meta-Llama-3-8B-Instruct"
)
"""
