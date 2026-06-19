import os

def get_env(key: str, default=None, required: bool = False):
    value = os.getenv(key, default)
    if required and value is None:
        raise ValueError(f"필수 환경변수 '{key}'가 설정되지 않았습니다.")
    return value

def get_env_bool(key: str, default: bool = False) -> bool:
    value = os.getenv(key, str(default)).lower()
    return value in ("true", "1", "yes", "on")

def get_env_int(key: str, default: int = 0) -> int:
    return int(os.getenv(key, str(default)))

# 사용 예
OPENAI_API_KEY = get_env("OPENAI_API_KEY", required=True)
DEBUG = get_env_bool("DEBUG", default=False)
MAX_TOKENS = get_env_int("MAX_TOKENS", default=1000)
