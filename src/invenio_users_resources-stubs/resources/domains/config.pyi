# Written by rpte-stubs. Put changes into stubs.toml, not here. 5ad9494804b30c63
from collections.abc import Mapping

from flask_resources import RequestBodyParser, ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig
from marshmallow.fields import Field

type _Fields = Mapping[str, Field]

class DomainsResourceConfig(RecordResourceConfig):
    blueprint_name: str
    url_prefix: str
    request_headers: _Fields
    request_body_parsers: Mapping[str, RequestBodyParser]
    default_content_type: str
    response_handlers: dict[str, ResponseHandler]
    default_accept_mimetype: str
