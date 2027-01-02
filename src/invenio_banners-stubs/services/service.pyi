# Written by rpte-stubs. Put changes into stubs.toml, not here. a1e21c1a31d65733
from datetime import date
from typing import Any

from flask_principal import Identity
from invenio_banners.services.config import BannerServiceConfig
from invenio_banners.services.results import BannerItem, BannerList
from invenio_db.uow import UnitOfWork, unit_of_work as unit_of_work
from invenio_records_resources.services import RecordService as RecordService
from invenio_records_resources.services.base import LinksTemplate as LinksTemplate
from invenio_records_resources.services.base.utils import map_search_params as map_search_params

from ..records.models import BannerModel as BannerModel
from ..utils import strtobool as strtobool

type _JSON = dict[str, Any]

class BannerService(RecordService):
    config: BannerServiceConfig | type[BannerServiceConfig]  # type: ignore

    def read(self, identity: Identity, id: int) -> BannerItem: ...
    def search(self, identity: Identity, params: _JSON) -> BannerList: ...
    def create(
        self, identity: Identity, data: _JSON, raise_errors: bool = True, uow: UnitOfWork | None = None
    ) -> BannerItem: ...
    def delete(self, identity: Identity, id: int, uow: UnitOfWork | None = None) -> BannerItem: ...
    def update(self, identity: Identity, id: int, data: _JSON, uow: UnitOfWork | None = None) -> BannerItem: ...
    def disable_expired(self, identity: Identity, uow: UnitOfWork | None = None) -> None: ...
    def _validate_bool(self, value: str | bool | int) -> bool | None: ...
    def _validate_datetime(self, value: str) -> date | None: ...
