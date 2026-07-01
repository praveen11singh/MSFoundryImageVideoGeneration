import os

from dotenv import load_dotenv

load_dotenv()

REQUIRED_ENV_VARS = [
    "FOUNDRY_PROJECT_ENDPOINT",
    "IMAGE_DEPLOYMENT_NAME",
    "VIDEO_ENDPOINT",
    "VIDEO_DEPLOYMENT_NAME",
    "VIDEO_API_KEY",
]


def get_missing_env_vars() -> list[str]:
    return [name for name in REQUIRED_ENV_VARS if not os.environ.get(name)]


def has_image_api_key() -> bool:
    return bool(os.environ.get("IMAGE_API_KEY") or os.environ.get("VIDEO_API_KEY"))
