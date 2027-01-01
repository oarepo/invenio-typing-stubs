# Written by rpte-stubs. Put changes into stubs.toml, not here. 0237eea23ce3ead2
from typing import Any

from flask.wrappers import Response
from invenio_records_resources.resources import RecordResource
from invenio_requests.resources.files.config import RequestFilesResourceConfig
from invenio_requests.services.files.service import RequestFilesService

type _JSON = dict[str, Any]

class RequestFilesResource(RecordResource):
    config: type[RequestFilesResourceConfig]  # type: ignore
    service: RequestFilesService  # type: ignore

    def create_url_rules(self) -> list[_JSON]: ...
    def create(self) -> tuple[_JSON, int]: ...
    def delete(self) -> tuple[str, int]: ...
    def read(self) -> Response: ...
