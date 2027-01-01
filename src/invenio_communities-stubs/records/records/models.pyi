# Written by rpte-stubs. Put changes into stubs.toml, not here. f061ba2304684062
from invenio_records.models import RecordMetadataBase
from invenio_requests.records.models import RequestMetadata
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.sql.schema import Column

class CommunityRelationMixin:
    __record_model__: type[RecordMetadataBase] | None
    __request_model__: type[RequestMetadata] | None

    @declared_attr
    def community_id(cls) -> Column: ...
    @declared_attr
    def record_id(cls) -> Column: ...
    @declared_attr
    def request_id(cls) -> Column: ...
