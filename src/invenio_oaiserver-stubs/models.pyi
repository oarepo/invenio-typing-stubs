# Written by rpte-stubs. Put changes into stubs.toml, not here. c4c9f1115940e1cf
from invenio_db import db as db
from invenio_i18n import lazy_gettext as _
from sqlalchemy.orm import validates
from sqlalchemy.orm.attributes import InstrumentedAttribute

from .errors import OAISetSpecUpdateError as OAISetSpecUpdateError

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
