import os
from dotenv import load_dotenv

load_dotenv()

# LLM settings
LMSTUDIO_BASE_URL = os.getenv("LMSTUDIO_BASE_URL", "http://localhost:1234/v1")
LMSTUDIO_API_KEY = os.getenv("LMSTUDIO_API_KEY", "lm-studio")
LLM_MODEL = os.getenv("LLM_MODEL", "gemma-4-e4b")
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.7"))

# Agent settings
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

# Tool settings
STOCK_HISTORY_PERIOD = "1y"  # Not environment-specific
