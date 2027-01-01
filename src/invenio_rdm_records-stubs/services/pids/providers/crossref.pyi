# Written by rpte-stubs. Put changes into stubs.toml, not here. 06a08b016442f79b
from collections.abc import Callable
from typing import Any

import idutils as idutils
from flask.app import Flask
from invenio_drafts_resources.records.api import Draft, Record as _Record
from invenio_i18n import lazy_gettext as _
from invenio_pidstore.models import PersistentIdentifier, PIDStatus as PIDStatus
from invenio_rdm_records.records.api import RDMParent, RDMRecord
from invenio_rdm_records.utils import ChainObject
from invenio_records_resources.records.api import Record

from ....resources.serializers import CrossrefXMLSerializer as CrossrefXMLSerializer
from .base import PIDProvider as PIDProvider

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
    def generate_doi(self, record: Record, **kwargs: Any) -> str: ...
    def deposit(self, input_xml: str) -> str: ...

class CrossrefPIDProvider(PIDProvider):
    serializer: CrossrefXMLSerializer
    client: CrossrefClient

    def __init__(
        self,
        id_: str,
        client: CrossrefClient | None = None,
        serializer: CrossrefXMLSerializer | None = None,
        pid_type: str = "doi",
        default_status: PIDStatus = ...,
        **kwargs: Any,
    ) -> None: ...
    def generate_id(self, record: Draft | Record, **kwargs: Any) -> str: ...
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
        self, record: Draft | _Record, identifier: str | None = None, provider: str | None = None, **kwargs: Any
    ) -> tuple[bool, list[dict[str, Any]]]: ...
    def create_and_reserve(self, record: RDMRecord, **kwargs: Any) -> None: ...
