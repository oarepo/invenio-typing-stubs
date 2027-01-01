# Written by rpte-stubs. Put changes into stubs.toml, not here. 47fce74e0760342a
from invenio_db import db as db
from invenio_records.models import RecordMetadataBase as RecordMetadataBase
from sqlalchemy.orm.attributes import InstrumentedAttribute

class AuditLog(db.Model, RecordMetadataBase):
    __tablename__: str
    encoder: None
    action: InstrumentedAttribute[str]
    resource_type: InstrumentedAttribute[str]
    user_id: InstrumentedAttribute[str]
