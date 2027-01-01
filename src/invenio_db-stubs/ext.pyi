# Written by rpte-stubs. Put changes into stubs.toml, not here. ac37987908da9540
from collections.abc import Callable
from logging import Logger
from typing import Any

from alembic.runtime.migration import MigrationContext, MigrationStep
from flask.app import Flask
from flask_alembic import Alembic
from invenio_db.shared import SQLAlchemy
from sqlalchemy_continuum.manager import VersioningManager

logger: Logger

class InvenioAlembic(Alembic):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _set_lock_timeout(self) -> None: ...
    def run_migrations(
        self, fn: Callable[[str | list[str] | tuple[str, ...], MigrationContext], list[MigrationStep]], **kwargs: Any
    ) -> None: ...

class InvenioDB(object):
    alembic: InvenioAlembic
    versioning_manager: VersioningManager

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(self, app: Flask, **kwargs: Any) -> None: ...
    def init_db(self, app: Flask, entry_point_group: str = "invenio_db.models", **kwargs: Any) -> None: ...
    def init_versioning(
        self, app: Flask, database: SQLAlchemy, versioning_manager: VersioningManager | None = None
    ) -> None: ...
