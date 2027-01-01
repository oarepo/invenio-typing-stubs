# Written by rpte-stubs. Put changes into stubs.toml, not here. 4e234a6da70a296d
from invenio_drafts_resources.resources.records.args import SearchRequestArgsSchema
from marshmallow.fields import Boolean, String

class RDMSearchRequestArgsSchema(SearchRequestArgsSchema):
    style: String
    locale: String
    status: String
    include_deleted: Boolean
    shared_with_me: Boolean
