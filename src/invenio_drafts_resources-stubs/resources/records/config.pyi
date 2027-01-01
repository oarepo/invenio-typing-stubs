# Written by rpte-stubs. Put changes into stubs.toml, not here. 8500f97a2f2f700a
from invenio_records_resources.resources import RecordResourceConfig as RecordResourceConfigBase

from .args import SearchRequestArgsSchema

class RecordResourceConfig(RecordResourceConfigBase):
    url_prefix: str
    routes: dict[str, str]
    request_search_args: type[SearchRequestArgsSchema]
