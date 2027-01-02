# Written by rpte-stubs. Put changes into stubs.toml, not here. c6fcba4c35330e76
from typing import Any

from _typeshed import Incomplete
from flask_principal import Identity
from flask_sqlalchemy.pagination import Pagination
from invenio_db import db as db
from invenio_db.uow import UnitOfWork
from invenio_i18n import lazy_gettext as _
from invenio_oaiserver.models import OAISet as OAISet
from invenio_oaiserver.percolator import _new_percolator as _new_percolator
from invenio_rdm_records.oaiserver.services.config import OAIPMHServerServiceConfig
from invenio_rdm_records.oaiserver.services.results import OAIMetadataFormatList, OAISetItem, OAISetList
from invenio_records_resources.services import Service as Service
from invenio_records_resources.services.base import LinksTemplate as LinksTemplate
from invenio_records_resources.services.base.utils import map_search_params as map_search_params
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper as ServiceSchemaWrapper
from invenio_records_resources.services.uow import unit_of_work as unit_of_work

from .errors import (
    OAIPMHSetDoesNotExistError as OAIPMHSetDoesNotExistError,
    OAIPMHSetNotEditable as OAIPMHSetNotEditable,
    OAIPMHSetSpecAlreadyExistsError as OAIPMHSetSpecAlreadyExistsError,
)
from .uow import OAISetCommitOp as OAISetCommitOp, OAISetDeleteOp as OAISetDeleteOp

type _JSON = dict[str, Any]

class OAIPagination(Pagination):
    def _query_items(self) -> list[dict[str, str]]: ...
    def _query_count(self) -> int: ...

class OAIPMHServerService(Service):
    extra_reserved_prefixes: dict[str, Incomplete]
    _schema: ServiceSchemaWrapper
    _metadata_format_schema: ServiceSchemaWrapper
    config: OAIPMHServerServiceConfig | type[OAIPMHServerServiceConfig]  # type: ignore

    def __init__(
        self,
        config: OAIPMHServerServiceConfig | type[OAIPMHServerServiceConfig],
        extra_reserved_prefixes: set[str] | None = None,
    ) -> None: ...
    @property
    def schema(self) -> ServiceSchemaWrapper: ...
    @property
    def links_item_tpl(self) -> LinksTemplate: ...
    @property
    def reserved_prefixes(self) -> set[str]: ...
    def _get_one(self, raise_error: bool = True, **kwargs: Any) -> tuple[OAISet | None, list[str]]: ...
    def _validate_spec(self, spec: str) -> None: ...
    def create(self, identity: Identity, data: _JSON, uow: UnitOfWork | None = None) -> OAISetItem: ...
    def read(self, identity: Identity, id_: int) -> OAISetItem: ...
    def search(self, identity: Identity, params: _JSON) -> OAISetList: ...
    def update(self, identity: Identity, id_: int, data: _JSON, uow: UnitOfWork | None = None) -> OAISetItem: ...
    def delete(self, identity: Identity, id_: int, uow: UnitOfWork | None = None) -> bool: ...
    def read_all_formats(self, identity: Identity) -> OAIMetadataFormatList: ...
    def rebuild_index(self, identity: Identity) -> bool: ...
