# Written by rpte-stubs. Put changes into stubs.toml, not here. 17cc2d27536fc676
from datetime import date, datetime, timedelta
from typing import Any
from uuid import UUID

from flask_principal import Need
from invenio_db import db
from sqlalchemy.orm.attributes import InstrumentedAttribute

type _JSON = dict[str, Any]

class AccessRequestToken(db.Model):
    __tablename__: str
    id: InstrumentedAttribute[UUID]
    token: InstrumentedAttribute[str]
    created: InstrumentedAttribute[datetime]
    expires_at: InstrumentedAttribute[datetime]
    email: InstrumentedAttribute[str]
    full_name: InstrumentedAttribute[str]
    message: InstrumentedAttribute[str]
    record_pid: InstrumentedAttribute[str]
    consent_to_share_personal_data: InstrumentedAttribute[str]

    def delete(self) -> None: ...
    def to_dict(self) -> _JSON: ...
    @property
    def need(self) -> Need: ...
    @property
    def is_expired(self) -> bool: ...
    @classmethod
    def get_by_token(cls, token: str) -> AccessRequestToken: ...
    @classmethod
    def create(
        cls,
        email: str,
        full_name: str,
        message: str,
        record_pid: str,
        shelf_life: timedelta | None = None,
        expires_at: date | datetime | None = None,
        consent: bool | str = False,
    ) -> AccessRequestToken: ...
