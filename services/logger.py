import json
import logging
from logging import Logger
from typing import Any, Dict

from app.deps import get_settings

_configured = False


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        log_payload: Dict[str, Any] = {
            "level": record.levelname,
            "name": record.name,
            "message": record.getMessage(),
            "time": self.formatTime(record, self.datefmt),
        }
        if record.exc_info:
            log_payload["exc_info"] = self.formatException(record.exc_info)
        return json.dumps(log_payload, ensure_ascii=True)


def _configure_root_logger() -> None:
    global _configured
    if _configured:
        return

    settings = get_settings()
    level = getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)

    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())

    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    root_logger.handlers = [handler]

    _configured = True


def get_logger(name: str) -> Logger:
    _configure_root_logger()
    return logging.getLogger(name)
