# Written by rpte-stubs. Put changes into stubs.toml, not here. 8598fca8e0f519b3
from datetime import datetime
from typing import Any
from uuid import UUID

from flask_principal import Need
from invenio_db import db as db
from sqlalchemy.orm.attributes import InstrumentedAttribute

from .errors import InvalidPermissionLevelError as InvalidPermissionLevelError
from .permissions import LinkNeed as LinkNeed
from .serializers import (
    SecretLinkSerializer as SecretLinkSerializer,
    TimedSecretLinkSerializer as TimedSecretLinkSerializer,
)
from .signals import link_created as link_created, link_revoked as link_revoked

type _JSON = dict[str, Any]

SUPPORTED_DIGEST_ALGORITHMS: tuple[str, str]

class SecretLink(db.Model):
    __tablename__: str
    id: InstrumentedAttribute[UUID]
    token: InstrumentedAttribute[str]
    created: InstrumentedAttribute[datetime]
    expires_at: InstrumentedAttribute[datetime | None]
    permission_level: InstrumentedAttribute[str]
    origin: InstrumentedAttribute[str]
    description: InstrumentedAttribute[str]

    def revoke(self) -> None: ...
    def to_dict(self) -> _JSON: ...
    @property
    def need(self) -> Need: ...
    @property
    def extra_data(self) -> dict[str, str]: ...
    @property
    def is_expired(self) -> bool: ...
    @classmethod
    def get_by_token(cls, token: str) -> SecretLink | None: ...
    @classmethod
    def create(
        cls,
        permission_level: str,
        extra_data: dict[str, str] | None = None,
        expires_at: datetime | None = None,
        origin: str | None = None,
        description: str | None = None,
    ) -> SecretLink: ...
    @classmethod
    def validate_token(cls, token: str, expected_data: dict[str, str]) -> bool: ...
    @staticmethod
    def load_token(token: str, expected_data: dict[str, str] | None = None, force: bool = False) -> dict[str, Any]: ...
