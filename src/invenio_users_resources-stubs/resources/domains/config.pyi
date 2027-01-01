# Written by rpte-stubs. Put changes into stubs.toml, not here. 1106efcba948120f
from collections.abc import Mapping

from flask_resources import (
    JSONDeserializer as JSONDeserializer,
    JSONSerializer as JSONSerializer,
    RequestBodyParser as RequestBodyParser,
    ResponseHandler as ResponseHandler,
)
from invenio_records_resources.resources import RecordResourceConfig as RecordResourceConfig
from marshmallow.fields import Field

type _Fields = Mapping[str, Field]

class DomainsResourceConfig(RecordResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    request_headers: _Fields
    request_body_parsers: Mapping[str, RequestBodyParser]
    default_content_type: str
    response_handlers: Mapping[str, ResponseHandler]
    default_accept_mimetype: str
