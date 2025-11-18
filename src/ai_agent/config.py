"""
Configurações do Agente de IA
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

class Config:
    """Configurações do sistema"""
    
    # Diretório base do projeto
    BASE_DIR = Path(__file__).parent.parent.parent
    
    # Configurações da OpenAI (opcional - para usar GPT)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    
    # Configurações do agente
    AGENT_NAME = "Assistente IA"
    AGENT_VERSION = "0.1.0"
    
    # Configurações de logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # Arquivo para salvar lembretes
    REMINDERS_FILE = BASE_DIR / "data" / "reminders.json"
    
    # Configurações da API do clima (opcional)
    WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")
    
    @classmethod
    def ensure_data_dir(cls) -> None:
        """Garante que o diretório de dados existe"""
        data_dir = cls.BASE_DIR / "data"
        data_dir.mkdir(exist_ok=True)