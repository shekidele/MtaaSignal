from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
    llm_provider:str="offline"
    openai_api_key:str=""
    openai_base_url:str="https://api.openai.com/v1"
    openai_model:str="gpt-4o-mini"
    ollama_base_url:str="http://localhost:11434"
    ollama_model:str="llama3.1"
    max_position_pct:float=10
    max_portfolio_exposure_pct:float=60
    max_drawdown_pct:float=15
    model_config=SettingsConfigDict(env_file=".env",extra="ignore")
settings=Settings()
