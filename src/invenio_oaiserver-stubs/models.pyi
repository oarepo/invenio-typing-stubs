# Written by rpte-stubs. Put changes into stubs.toml, not here. 5129480dadc50e40
from invenio_db import db
from sqlalchemy.orm import validates
from sqlalchemy.orm.attributes import InstrumentedAttribute

class OAISet(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[int]
    spec: InstrumentedAttribute[str]
    name: InstrumentedAttribute[str | None]
    description: InstrumentedAttribute[str | None]
    search_pattern: InstrumentedAttribute[str | None]
    system_created: InstrumentedAttribute[bool]

    @validates("spec")
    def validate_spec(self, key: str, value: str) -> str: ...

__all__ = ("OAISet",)
