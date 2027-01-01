# Written by rpte-stubs. Put changes into stubs.toml, not here. 73be56b6567c2439
from uuid import UUID

from flask_sqlalchemy.query import Query
from invenio_communities.communities.records.api import Community
from invenio_records.systemfields import SystemFieldContext

class CommunitiesFieldContext(SystemFieldContext):
    def query_by_community(self, community_or_id: Community | UUID | str) -> Query: ...
