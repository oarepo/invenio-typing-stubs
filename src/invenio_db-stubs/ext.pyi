# Written by rpte-stubs. Put changes into stubs.toml, not here. cf3e3d5ee9148e24
from collections.abc import Callable
from logging import Logger
from typing import Any

from alembic.runtime.migration import MigrationContext, MigrationStep
from flask.app import Flask
from flask_alembic import Alembic
from invenio_base.utils import entry_points as entry_points, obj_or_import_string as obj_or_import_string
from invenio_db.shared import SQLAlchemy
from sqlalchemy_continuum.manager import VersioningManager

from .cli import db as db_cmd
from .shared import db as db
from .utils import (
    _track_writes as _track_writes,
    alembic_render_item as alembic_render_item,
    versioning_models_registered as versioning_models_registered,
)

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
