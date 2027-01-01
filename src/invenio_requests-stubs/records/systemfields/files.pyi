# Written by rpte-stubs. Put changes into stubs.toml, not here. 03aca105e6977c7c
from typing import Any

from invenio_records_resources.records.systemfields.files.field import FilesField
from invenio_requests.records.api import Request

class RequestFilesField(FilesField):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def __set__(self, record: Request, value: dict[str, Any]) -> None: ...
