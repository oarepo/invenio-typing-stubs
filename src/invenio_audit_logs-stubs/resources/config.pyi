# Written by rpte-stubs. Put changes into stubs.toml, not here. 8f226529fcb7c96f
from collections.abc import Mapping

from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import (
    RecordResourceConfig as RecordResourceConfig,
    SearchRequestArgsSchema as SearchRequestArgsSchema,
)
from invenio_records_resources.services.base.config import ConfiguratorMixin as ConfiguratorMixin
from marshmallow.fields import UUID, Field, String

class AuditLogSearchRequestArgsSchema(SearchRequestArgsSchema):
    id: UUID
    resource_id: String
    resource_type: String
    user_id: String
    action: String

class AuditLogResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[AuditLogSearchRequestArgsSchema]
    response_handlers: Mapping[str, ResponseHandler]
