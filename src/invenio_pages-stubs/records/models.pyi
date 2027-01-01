# Written by rpte-stubs. Put changes into stubs.toml, not here. 43df4df1123e27b3
from builtins import list as _list
from typing import Any

from _typeshed import Incomplete
from flask_sqlalchemy.pagination import QueryPagination
from invenio_db import db as db
from sqlalchemy.orm import validates
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.elements import BooleanClauseList
from sqlalchemy.sql.schema import UniqueConstraint

from .errors import PageNotCreatedError as PageNotCreatedError, PageNotFoundError as PageNotFoundError

class PageModel(db.Model, db.Timestamp):
    __versioned__: dict[str, Incomplete]
    __tablename__: str
    id: InstrumentedAttribute[int]
    url: InstrumentedAttribute[str]
    title: InstrumentedAttribute[str]
    lang: InstrumentedAttribute[str]
    content: InstrumentedAttribute[str]
    description: InstrumentedAttribute[str]
    template_name: InstrumentedAttribute[str]
    __table_args__: tuple[UniqueConstraint]

    @classmethod
    def create(cls, data: dict[str, str]) -> PageModel: ...
    @classmethod
    def get_by_url(cls, url: str, lang: str = "en") -> PageModel: ...
    @classmethod
    def get(cls, id: int | str) -> PageModel: ...
    @classmethod
    def search(cls, search_params: dict[str, Any], filters: _list[BooleanClauseList]) -> QueryPagination: ...
    @classmethod
    def update(cls, data: dict[str, str], id: int) -> None: ...
    @classmethod
    def delete(cls, page: PageModel) -> None: ...
    @classmethod
    def delete_all(cls) -> None: ...
    @validates("template_name")
    def validate_template_name(self, key: str, value: str) -> str: ...
    def __repr__(self) -> str: ...

class PageList(db.Model):
    __versioned__: dict[str, Any]
    __tablename__: str
    id: InstrumentedAttribute[int]
    list_id: InstrumentedAttribute[int]
    page_id: InstrumentedAttribute[int]
    order: InstrumentedAttribute[int]
    list: InstrumentedAttribute[PageModel]
    page: InstrumentedAttribute[PageModel]
