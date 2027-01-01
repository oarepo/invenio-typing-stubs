# Written by rpte-stubs. Put changes into stubs.toml, not here. 2ed3e082300b6380
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema as SearchRequestArgsSchema
from marshmallow.fields import Boolean, String

class CommunitiesSearchRequestArgsSchema(SearchRequestArgsSchema):
    status: String
    include_deleted: Boolean
