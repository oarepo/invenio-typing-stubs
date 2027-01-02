# Written by rpte-stubs. Put changes into stubs.toml, not here. 7f8e06ef9d93feb8
from typing import Any

from flask.wrappers import Response
from flask_resources import (
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_records_resources.resources import RecordResource as RecordResource
from invenio_records_resources.resources.files.resource import request_stream as request_stream
from invenio_records_resources.resources.records.resource import (
    request_extra_args as request_extra_args,
    request_headers as request_headers,
    request_view_args as request_view_args,
)
from invenio_requests.resources.files.config import RequestFilesResourceConfig
from invenio_requests.services.files.service import RequestFilesService

type _JSON = dict[str, Any]

class RequestFilesResource(RecordResource):
    config: RequestFilesResourceConfig | type[RequestFilesResourceConfig]  # type: ignore
    service: RequestFilesService  # type: ignore

    def create_url_rules(self) -> list[_JSON]: ...
    def create(self) -> tuple[_JSON, int]: ...
    def delete(self) -> tuple[str, int]: ...
    def read(self) -> Response: ...
