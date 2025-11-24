# from pydantic_settings import BaseSettings

# from pydantic import BaseSettings
# from pydantic import BaseSettings

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./multimodal_advanced.db"
    JWT_SECRET: str = "super-secret-change-me"
    VLM_MODEL_ID: str = "salesforce/blip2-flan-t5-xl"
    LLM_MODEL_ID: str = "meta-llama/Llama-2-7b-chat-hf"
    HF_TOKEN: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()
