from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import AnyHttpUrl
from typing import List, Optional, Union
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(ROOT_DIR / '.env'),
        env_ignore_empty=True,
        case_sensitive=False,
        extra='ignore',
    )

    app_name: str = "KisanMitra Backend"
    app_env: str = "development"
    app_debug: bool = True

    api_prefix: str = "/api"

    cors_origins: Union[List[AnyHttpUrl], List[str]] = ["http://localhost:8501"]

    log_level: str = "INFO"

    rate_limit_per_minute: int = 120

    # Providers
    cerebras_api_base: str = "https://api.cerebras.ai/v1"
    cerebras_api_key: Optional[str] = None
    cerebras_model: str = "llama-3.3-70b"

    deepgram_api_key: Optional[str] = None

    # ElevenLabs
    elevenlabs_api_key: Optional[str] = None
    eleven_api_key: Optional[str] = None  # accept alternate env name
    eleven_voice_id: Optional[str] = None

    # LiveKit
    livekit_api_key: Optional[str] = None
    livekit_api_secret: Optional[str] = None
    livekit_host: Optional[str] = None


settings = Settings()
