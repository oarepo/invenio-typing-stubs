# Written by rpte-stubs. Put changes into stubs.toml, not here. fee6cf8125cf9fa1
from datetime import datetime
from typing import Any

from itsdangerous._json import _CompactJSON
from itsdangerous.serializer import Serializer, _PDataSerializer
from itsdangerous.signer import HMACAlgorithm, NoneAlgorithm, Signer

class JSONWebSignatureSerializer(Serializer):
    jws_algorithms: dict[str, HMACAlgorithm | NoneAlgorithm]
    default_algorithm: str
    default_serializer: type[_CompactJSON]
    algorithm_name: str
    algorithm: HMACAlgorithm

    def __init__(
        self,
        secret_key: str,
        salt: str | None = None,
        serializer: _PDataSerializer[Any] | None = None,
        serializer_kwargs: dict[str, bool] | None = None,
        signer: type[Signer] | None = None,
        signer_kwargs: dict[str, Any] | None = None,
        algorithm_name: str | None = None,
    ) -> None: ...
    def load_payload(
        self, payload: bytes, serializer: _PDataSerializer[Any] | None = None, return_header: bool = False
    ) -> tuple[dict[str, Any] | str, dict[str, int | str]]: ...
    def dump_payload(self, header: dict[str, int | str], obj: dict[str, Any] | str) -> bytes: ...
    def make_algorithm(self, algorithm_name: str) -> HMACAlgorithm: ...
    def make_signer(self, salt: str | None = None, algorithm: HMACAlgorithm | None = None) -> Signer: ...
    def make_header(self, header_fields: dict[str, Any] | None) -> dict[str, str]: ...
    def dumps(
        self, obj: dict[str, Any] | str, salt: str | None = None, header_fields: dict[str, Any] | None = None
    ) -> bytes: ...
    def loads(
        self, s: str, salt: str | None = None, return_header: bool = False
    ) -> dict[str, Any] | tuple[str, dict[str, int | str]]: ...
    def loads_unsafe(
        self, s: bytes, salt: str | bytes | None = None, return_header: bool = False
    ) -> tuple[bool, dict[str, int] | None]: ...

class TimedJSONWebSignatureSerializer(JSONWebSignatureSerializer):
    DEFAULT_EXPIRES_IN: int
    expires_in: int

    def __init__(self, secret_key: str, expires_in: int | None = None, **kwargs: Any) -> None: ...
    def make_header(self, header_fields: dict[str, int | str] | None) -> dict[str, int | str]: ...
    def loads(self, s: str, salt: str | None = None, return_header: bool = False) -> str: ...
    def get_issue_date(self, header: dict[str, int | str]) -> datetime | None: ...
    def now(self) -> int: ...
