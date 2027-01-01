# Written by rpte-stubs. Put changes into stubs.toml, not here. 774b509df9145229
from collections.abc import Callable
from typing import Any

from datacite.errors import DataCiteError
from datacite.rest_client import DataCiteRESTClient as _DataCiteRESTClient
from flask.app import Flask
from invenio_drafts_resources.records.api import Draft, Record as _Record
from invenio_i18n import lazy_gettext as _
from invenio_pidstore.models import PersistentIdentifier, PIDStatus as PIDStatus
from invenio_rdm_records.records.api import RDMDraft, RDMParent, RDMRecord
from invenio_records_resources.records.api import Record

from ....resources.serializers import DataCite45JSONSerializer as DataCite45JSONSerializer
from ....utils import ChainObject as ChainObject
from .base import PIDProvider as PIDProvider

class DataCiteClient:
    name: str
    _config_prefix: str
    _config_overrides: dict[str, bool | str | list[str] | Callable[[str, RDMDraft | RDMParent | RDMRecord], str]]
    _api: _DataCiteRESTClient | None

    def __init__(
        self,
        name: str,
        config_prefix: str | None = None,
        config_overrides: dict[str, bool | str | list[str] | Callable[[str, RDMDraft | RDMParent | RDMRecord], str]]
        | None = None,
        **kwargs: Any,
    ) -> None: ...
    def cfgkey(self, key: str) -> str: ...
    def cfg(
        self, key: str, default: bool | str | None = None
    ) -> bool | Callable[[str, RDMDraft | RDMParent | RDMRecord], str] | list[str] | str: ...
    def generate_doi(self, record: Draft | Record, **kwargs: Any) -> str: ...
    def check_credentials(self, **kwargs: Any) -> None: ...
    @property
    def api(self) -> _DataCiteRESTClient: ...

class DataCitePIDProvider(PIDProvider):
    serializer: DataCite45JSONSerializer
    client: DataCiteClient

    def __init__(
        self,
        id_: str,
        client: DataCiteClient | None = None,
        serializer: DataCite45JSONSerializer | None = None,
        pid_type: str = "doi",
        default_status: PIDStatus = ...,
        **kwargs: Any,
    ) -> None: ...
    @staticmethod
    def _log_errors(exception: DataCiteError) -> None: ...
    def generate_id(self, record: Draft | Record, **kwargs: Any) -> str: ...
    @classmethod
    def is_enabled(cls, app: Flask) -> bool: ...
    def can_modify(self, pid: PersistentIdentifier, **kwargs: Any) -> bool: ...
    def register(
        self, pid: PersistentIdentifier, record: dict[str, Any] | RDMRecord | ChainObject, **kwargs: Any
    ) -> bool: ...
    def update(
        self,
        pid: PersistentIdentifier,
        record: dict[str, Any] | RDMRecord | ChainObject,
        url: str | None = None,
        **kwargs: Any,
    ) -> bool: ...
    def restore(self, pid: PersistentIdentifier, **kwargs: Any) -> None: ...
    def delete(self, pid: PersistentIdentifier, **kwargs: Any) -> bool | None: ...
    def validate(
        self, record: Draft | _Record, identifier: str | None = None, provider: str | None = None, **kwargs: Any
    ) -> tuple[bool, list[dict[str, Any]]]: ...
    def validate_restriction_level(self, record: RDMDraft, identifier: str | None = None, **kwargs: Any) -> None: ...
    def create_and_reserve(self, record: Record, **kwargs: Any) -> None: ...
