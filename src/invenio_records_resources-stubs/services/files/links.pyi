# Written by rpte-stubs. Put changes into stubs.toml, not here. 9fc05e619392b7f4
from flask_principal import Identity
from invenio_records_resources.records.api import FileRecord

from ..base import EndpointLink, Link

class FileLink(Link):
    @staticmethod
    def vars(file_record: FileRecord, vars: dict[str, Identity | str]) -> None: ...

class FileEndpointLink(EndpointLink):
    @staticmethod
    def vars(file_record: FileRecord, vars: dict[str, Identity | str]) -> None: ...
