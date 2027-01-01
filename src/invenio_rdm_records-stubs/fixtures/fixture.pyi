# Written by rpte-stubs. Put changes into stubs.toml, not here. 96f0d8e93ac4b43b
from pathlib import Path
from typing import Any

from celery.app.task import Task

class FixtureMixin:
    _search_paths: list[Path]
    _filename: str
    create_record_func: Task | None
    _delay: bool

    def __init__(
        self, search_paths: list[Path], filename: str, create_record_func: Task | None = None, delay: bool = True
    ) -> None: ...
    def load(self) -> None: ...
    def read(self) -> list[dict[str, Any]] | None: ...
    def create_record(self, *args: Any, **kwargs: Any) -> None: ...
