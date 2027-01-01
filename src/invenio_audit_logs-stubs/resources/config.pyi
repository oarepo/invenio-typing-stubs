# Written by rpte-stubs. Put changes into stubs.toml, not here. 1d9b97154a2d7d68
from collections.abc import Mapping

from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig, SearchRequestArgsSchema
from invenio_records_resources.services.base.config import ConfiguratorMixin
from marshmallow.fields import UUID, Field, String

class AuditLogSearchRequestArgsSchema(SearchRequestArgsSchema):
    id: UUID
    resource_id: String
    resource_type: String
    user_id: String
    action: String

class AuditLogResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[AuditLogSearchRequestArgsSchema]
    response_handlers: dict[str, ResponseHandler]
