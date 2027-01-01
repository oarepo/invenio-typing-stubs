# Written by rpte-stubs. Put changes into stubs.toml, not here. 4b8619cb85733565
from collections.abc import Mapping, Sequence
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import EndpointLink as EndpointLink, FileServiceConfig as FileServiceConfig
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
)
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from invenio_records_resources.services.files.links import FileEndpointLink as FileEndpointLink
from invenio_records_resources.services.records.results import RecordItem as RecordItem
from marshmallow.schema import Schema

from ...records.api import Request as Request, RequestFile as RequestFile
from ..permissions import PermissionPolicy as PermissionPolicy
from ..schemas import RequestFileSchema as RequestFileSchema

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]

class RequestFileItem(RecordItem):
    _record: RequestFile

    @property
    def id(self) -> UUID | None: ...

class RequestFileEndpointLink(EndpointLink):
    @staticmethod
    def vars(obj: RequestFile, vars: dict[str, Identity | str]) -> None: ...

class RequestFilesServiceConfig(FileServiceConfig, ConfiguratorMixin):
    service_id: str
    permission_action_prefix: str
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[RequestFileItem]
    record_cls: type[RequestFile]
    schema: type[Schema] | None
    request_cls: type[Request]
    indexer_queue_name: str
    links_item: _Links
    file_links_item: Mapping[str, EndpointLink]
    components: Sequence[type[BaseServiceComponent]]
