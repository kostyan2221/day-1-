from typing import Dict

APP_NAME: str = "TaskFlow CLI"
VERSION: str = "0.1.0"

PRIORITY_LEVELS: Dict[str, int] = {
    "LOW": 1,
    "MEDIUM": 2,
    "HIGH": 3,
    "CRITICAL": 4,
}

def get_banner() -> str:
    return f"{APP_NAME} v{VERSION} — Модульный трекер задач"

def is_valid_priority(priority: int) -> bool:
    return priority in PRIORITY_LEVELS.values()
