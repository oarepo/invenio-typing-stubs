# Written by rpte-stubs. Put changes into stubs.toml, not here. 1bb4205d33742e39
from datetime import datetime
from typing import Any

from flask_sqlalchemy.pagination import QueryPagination
from invenio_db import db as db
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.elements import OperatorExpression

from ..resources.errors import BannerNotExistsError as BannerNotExistsError

class BannerModel(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[int]
    message: InstrumentedAttribute[str]
    url_path: InstrumentedAttribute[str | None]
    category: InstrumentedAttribute[str]
    start_datetime: InstrumentedAttribute[datetime]
    end_datetime: InstrumentedAttribute[datetime | None]
    active: InstrumentedAttribute[bool]

    @classmethod
    def create(cls, data: dict[str, bool | datetime | str | None]) -> BannerModel: ...
    @classmethod
    def update(cls, data: dict[str, bool | datetime | str], id: int) -> None: ...
    @classmethod
    def get(cls, id: int) -> BannerModel: ...
    @classmethod
    def delete(cls, banner: BannerModel) -> None: ...
    @classmethod
    def get_active(cls, url_path: str) -> list[BannerModel]: ...
    @classmethod
    def search(
        cls, search_params: dict[str, Any], filters: list[OperatorExpression] | None = None
    ) -> QueryPagination: ...
    @classmethod
    def disable_expired(cls) -> None: ...
