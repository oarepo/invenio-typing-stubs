# Written by rpte-stubs. Put changes into stubs.toml, not here. da05e81048b24ee1
from typing import Any

from flask.app import Flask
from flask_babel.speaklater import LazyString
from invenio_pidstore.models import PersistentIdentifier
from invenio_rdm_records.records.api import RDMDraft, RDMRecord

from .base import PIDProvider

class BlockedPrefixes:
    _config_names: list[str]
    _prefixes: list[str]

    def __init__(self, prefixes: list[str] | None = None, config_names: list[str] | None = None) -> None: ...
    @property
    def prefixes(self) -> list[str]: ...
    def __call__(
        self, record: RDMDraft | RDMRecord | None, identifier: str, provider: str, errors: list[LazyString]
    ) -> None: ...

class ExternalPIDProvider(PIDProvider):
    _validators: list[BlockedPrefixes]

    def __init__(
        self, name: str, pid_type: str, validators: list[BlockedPrefixes] | None = None, **kwargs: Any
    ) -> None: ...
    @classmethod
    def is_enabled(cls, app: Flask) -> type[NotImplementedError]: ...
    def validate(
        self,
        record: RDMDraft | RDMRecord,
        identifier: str | None = None,
        provider: str | None = None,
        client: str | None = None,
        **kwargs: Any,
    ) -> tuple[bool, list[dict[str, Any]]]: ...
    def delete(self, pid: PersistentIdentifier, **kwargs: Any) -> bool: ...
