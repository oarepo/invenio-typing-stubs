# Written by rpte-stubs. Put changes into stubs.toml, not here. d5cd91350d0521e4
from uuid import UUID

from flask_sqlalchemy.query import Query
from invenio_communities.communities.records.api import Community
from invenio_records.systemfields import SystemFieldContext as SystemFieldContext

class CommunitiesFieldContext(SystemFieldContext):
    def query_by_community(self, community_or_id: Community | UUID | str) -> Query: ...
