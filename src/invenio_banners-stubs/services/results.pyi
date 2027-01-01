# Written by rpte-stubs. Put changes into stubs.toml, not here. dc708db935f7f705
from collections.abc import Iterator
from typing import Any

from flask_principal import Identity
from flask_sqlalchemy.pagination import QueryPagination
from invenio_banners.records.models import BannerModel
from invenio_banners.services.service import BannerService
from invenio_records_resources.services.base.links import LinksTemplate
from invenio_records_resources.services.records.results import RecordItem as RecordItem, RecordList as RecordList
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper

type _JSON = dict[str, Any]

class BannerItem(RecordItem):
    _data: dict[str, Any] | None
    _record: BannerModel

    def __init__(
        self,
        service: BannerService,
        identity: Identity,
        banner: BannerModel,
        links_tpl: LinksTemplate | None = None,
        errors: list[dict[str, Any]] | None = None,
        schema: ServiceSchemaWrapper | None = None,
    ) -> None: ...
    @property
    def data(self) -> _JSON: ...
    @property
    def id(self) -> int: ...

class BannerList(RecordList):
    def __init__(
        self,
        service: BannerService,
        identity: Identity,
        banners: QueryPagination,
        params: _JSON | None = None,
        links_tpl: LinksTemplate | None = None,
        links_item_tpl: LinksTemplate | None = None,
        schema: ServiceSchemaWrapper | None = None,
    ) -> None: ...
    @property
    def hits(self) -> Iterator[_JSON]: ...
    def to_dict(self) -> _JSON: ...
    @property
    def total(self) -> int: ...
    def banners_result(self) -> list[BannerModel]: ...
