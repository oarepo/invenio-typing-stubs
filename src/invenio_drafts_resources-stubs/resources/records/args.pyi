# Written by rpte-stubs. Put changes into stubs.toml, not here. 488a6d0a88909ab3
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema as SearchRequestArgsSchemaBase
from marshmallow.fields import Boolean

class SearchRequestArgsSchema(SearchRequestArgsSchemaBase):
    allversions: Boolean
    include_deleted: Boolean
