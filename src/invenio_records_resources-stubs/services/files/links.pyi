# Written by rpte-stubs. Put changes into stubs.toml, not here. d229f18554c0ae75
from flask_principal import Identity
from invenio_records_resources.records.api import FileRecord

from ..base import EndpointLink as EndpointLink, Link as Link

class FileLink(Link):
    @staticmethod
    def vars(file_record: FileRecord, vars: dict[str, Identity | str]) -> None: ...

class FileEndpointLink(EndpointLink):
    @staticmethod
    def vars(file_record: FileRecord, vars: dict[str, Identity | str]) -> None: ...
