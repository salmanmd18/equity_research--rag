from typing import Any

from prometheus_fastapi_instrumentator import Instrumentator

instrumentator = Instrumentator()
_instrumented = False


def instrument(app: Any) -> None:
    global _instrumented
    if not _instrumented:
        instrumentator.instrument(app)
        _instrumented = True
    instrumentator.expose(app, include_in_schema=False)
