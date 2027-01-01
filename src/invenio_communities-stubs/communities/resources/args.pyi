# Written by rpte-stubs. Put changes into stubs.toml, not here. 5b508110c9c2e592
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema
from marshmallow.fields import Boolean, String

class CommunitiesSearchRequestArgsSchema(SearchRequestArgsSchema):
    status: String
    include_deleted: Boolean
