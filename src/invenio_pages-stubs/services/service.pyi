# Written by rpte-stubs. Put changes into stubs.toml, not here. 0b036708b0f6b544
from datetime import datetime
from typing import Any

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_pages.services.config import PageServiceConfig
from invenio_pages.services.results import PageItem, PageList
from invenio_records_resources.services import RecordService as RecordService
from invenio_records_resources.services.base import LinksTemplate as LinksTemplate
from invenio_records_resources.services.base.utils import map_search_params as map_search_params
from invenio_records_resources.services.uow import unit_of_work as unit_of_work
from sqlalchemy.sql.elements import BooleanClauseList

from ..records.models import PageModel as Page

type _JSON = dict[str, Any]

class PageService(RecordService):
    config: PageServiceConfig | type[PageServiceConfig]  # type: ignore

    def create(self, identity: Identity, data: _JSON, uow: UnitOfWork | None = None) -> PageItem: ...
    def read_by_url(self, identity: Identity, url: str, lang: str) -> PageItem: ...
    def read(self, identity: Identity, id: int | str) -> PageItem: ...
    def search(self, identity: Identity, params: _JSON = ...) -> PageList: ...
    def update(self, identity: Identity, data: _JSON, id: int, uow: UnitOfWork | None = None) -> PageItem: ...
    def delete(self, identity: Identity, id: int | str, uow: UnitOfWork | None = None) -> PageItem: ...
    def delete_all(self, identity: Identity, uow: UnitOfWork | None = None) -> None: ...
    def _query_filter(self, query: str) -> BooleanClauseList: ...
    def _parse_datetime(self, value: str) -> datetime | None: ...
