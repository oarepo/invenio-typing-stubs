# Written by rpte-stubs. Put changes into stubs.toml, not here. ca4c6827b9a083c5
import sys
from collections.abc import Callable
from typing import Never

from celery.app.base import Celery as _Celery
from celery.beat import Service
from celery.local import Proxy

from .factory import create_ui as create_ui

celery: Proxy

if sys.platform == "darwin":
    def _load_celery_app() -> _Celery: ...
    def _reduce_celery_app(app: _Celery) -> tuple[Callable[[], _Celery], tuple[Never, ...]]: ...
    def _reduce_beat_service(service: Service) -> tuple[type[Service], tuple[_Celery, int, str, str]]: ...
