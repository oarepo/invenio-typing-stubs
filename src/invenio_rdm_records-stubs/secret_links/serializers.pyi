# Written by rpte-stubs. Put changes into stubs.toml, not here. 53da124f3f2039f5
from datetime import datetime
from typing import Any
from uuid import UUID

from itsdangerous import (
    JSONWebSignatureSerializer as JSONWebSignatureSerializer,
    Serializer,
    TimedJSONWebSignatureSerializer as TimedJSONWebSignatureSerializer,
)

class TokenSerializerMixin(Serializer):
    def create_token(self, obj_id: UUID, extra_data: dict[str, str] = ...) -> str: ...
    def validate_token(
        self, token: str, expected_data: dict[str, str] | None = None, force: bool = False
    ) -> dict[str, Any] | None: ...
    def load_token(self, token: str, force: bool = False) -> dict[str, Any]: ...

class TimedSecretLinkSerializer(TimedJSONWebSignatureSerializer, TokenSerializerMixin):
    def __init__(self, expires_at: datetime | None = None, **kwargs: Any) -> None: ...

class SecretLinkSerializer(JSONWebSignatureSerializer, TokenSerializerMixin):
    def __init__(self, **kwargs: Any) -> None: ...
