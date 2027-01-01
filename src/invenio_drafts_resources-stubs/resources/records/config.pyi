# Written by rpte-stubs. Put changes into stubs.toml, not here. a6348baeba875bcd
from invenio_records_resources.resources import RecordResourceConfig as RecordResourceConfigBase

from .args import SearchRequestArgsSchema as SearchRequestArgsSchema

class RecordResourceConfig(RecordResourceConfigBase):
    url_prefix: str | None
    routes: dict[str, str]
    request_search_args: type[SearchRequestArgsSchema]
