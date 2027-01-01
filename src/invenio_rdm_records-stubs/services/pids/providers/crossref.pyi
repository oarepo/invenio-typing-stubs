# Written by rpte-stubs. Put changes into stubs.toml, not here. 0671fa32e3eaa401
from collections.abc import Callable
from typing import Any

from flask.app import Flask
from invenio_pidstore.models import PersistentIdentifier, PIDStatus
from invenio_rdm_records.records.api import RDMDraft, RDMParent, RDMRecord
from invenio_rdm_records.utils import ChainObject

from ....resources.serializers import CrossrefXMLSerializer
from .base import PIDProvider

class CrossrefClient:
    TEST_API_URL: str
    API_URL: str
    name: str
    _config_prefix: str
    _config_overrides: dict[str, bool | str | list[str] | Callable[[str, RDMParent | RDMRecord], str]]
    timeout: int

    def __init__(
        self,
        name: str,
        config_prefix: str | None = None,
        config_overrides: dict[str, bool | str | list[str] | Callable[[str, RDMParent | RDMRecord], str]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    @property
    def test_mode(self) -> bool: ...
    @property
    def api_url(self) -> str: ...
    def cfgkey(self, key: str) -> str: ...
    def cfg(
        self, key: str, default: bool | str | None = None
    ) -> bool | str | list[str] | Callable[[str, RDMParent | RDMRecord], str]: ...
    def check_credentials(self, **kwargs: Any) -> bool: ...
    def generate_doi(self, record: RDMParent | RDMRecord, **kwargs: Any) -> str: ...
    def deposit(self, input_xml: str) -> str: ...

class CrossrefPIDProvider(PIDProvider):
    serializer: CrossrefXMLSerializer

    def __init__(
        self,
        id_: str,
        client: CrossrefClient | None = None,
        serializer: CrossrefXMLSerializer | None = None,
        pid_type: str = "doi",
        default_status: PIDStatus = ...,
        **kwargs: Any,
    ) -> None: ...
    def generate_id(self, record: RDMDraft | RDMParent | RDMRecord, **kwargs: Any) -> str: ...
    @classmethod
    def is_enabled(cls, app: Flask) -> bool: ...
    def can_modify(self, pid: PersistentIdentifier, **kwargs: Any) -> bool: ...
    def register(
        self,
        pid: PersistentIdentifier,
        record: dict[str, Any] | RDMRecord | ChainObject,
        url: str | None = None,
        **kwargs: Any,
    ) -> bool: ...
    def update(
        self,
        pid: PersistentIdentifier,
        record: dict[str, Any] | RDMRecord | ChainObject,
        url: str | None = None,
        **kwargs: Any,
    ) -> bool: ...
    def delete(self, pid: PersistentIdentifier, **kwargs: Any) -> bool: ...
    def validate(
        self, record: RDMDraft | RDMRecord, identifier: str | None = None, provider: str | None = None, **kwargs: Any
    ) -> tuple[bool, list[dict[str, Any]]]: ...
    def create_and_reserve(self, record: RDMRecord, **kwargs: Any) -> None: ...
