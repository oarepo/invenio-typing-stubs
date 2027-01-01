# Written by rpte-stubs. Put changes into stubs.toml, not here. 2bcd63d182c7e532
import sys
from collections.abc import Callable
from typing import Never

from celery.app.base import Celery as _Celery
from celery.beat import Service
from celery.local import Proxy

celery: Proxy

if sys.platform == "darwin":
    def _load_celery_app() -> _Celery: ...
    def _reduce_celery_app(app: _Celery) -> tuple[Callable[[], _Celery], tuple[Never, ...]]: ...
    def _reduce_beat_service(service: Service) -> tuple[type[Service], tuple[_Celery, int, str, str]]: ...
