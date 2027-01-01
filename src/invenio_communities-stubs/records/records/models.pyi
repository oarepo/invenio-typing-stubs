# Written by rpte-stubs. Put changes into stubs.toml, not here. 08c3180cf2f6ffdb
from invenio_db import db as db
from invenio_records.models import RecordMetadataBase
from invenio_requests.records.models import RequestMetadata as RequestMetadata
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.sql.schema import Column

from ...communities.records.models import CommunityMetadata as CommunityMetadata

class CommunityRelationMixin:
    __record_model__: type[RecordMetadataBase] | None
    __request_model__: type[RequestMetadata] | None

    @declared_attr
    def community_id(cls) -> Column: ...
    @declared_attr
    def record_id(cls) -> Column: ...
    @declared_attr
    def request_id(cls) -> Column: ...
