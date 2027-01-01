# Written by rpte-stubs. Put changes into stubs.toml, not here. 2ada6f9357edae81
from pathlib import Path
from typing import Any

from celery.app.task import Task

from .fixture import FixtureMixin

class CommunitiesFixture(FixtureMixin):
    logo_path: Path

    def __init__(
        self,
        search_paths: list[Path],
        filename: str,
        create_record_func: Task | None,
        logo_path: Path | None = None,
        delay: bool = True,
    ) -> None: ...
    def create(self, entry: dict[str, Any]) -> None: ...
