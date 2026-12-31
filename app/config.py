from pydantic_settings import BaseSettings
from functools import lru_cache
from dotenv import load_dotenv

#load .env to os.environ so that Langchain/Langsmith SDK can read tracing config

load_dotenv()

class Settings(BaseSettings):
    #LLM configuration

    groq_api_key:str
    primary_model:str ="groq:openai/gpt-oss-120b"
    fallback_model:str ="groq:openai/gpt-oss-20b"

    # Langsmith configuration
    
    langsmith_api_key:str
    langsmith_project:str="production-api-v2"
    langsmith_tracing:bool=True
    langsmith_endpoint:str

    #Application

    app_env:str="development"
    log_level:str="INFO"
    rate_limit:str="20/minute"
    cache_ttl_seconds:int=300
    max_retries:int=3

    model_config={"env_file":".env", "extra":"ignore"}

    @property
    def is_production(self):
        return self.app_env == "production"

@lru_cache
def get_settings()->Settings:
    """cached setting instance, load once and reused everywhere"""
    return Settings()



