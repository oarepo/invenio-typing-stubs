# Written by rpte-stubs. Put changes into stubs.toml, not here. 629d8ce84d1b2a7e
from typing import Any

from invenio_drafts_resources.records.api import Draft, Record
from invenio_i18n import lazy_gettext as _
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_pidstore.models import PersistentIdentifier, PIDStatus as PIDStatus
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.pids.providers.oai import OAIPIDProvider
from invenio_rdm_records.utils import ChainObject
from invenio_records_resources.records.api import Record as _Record

from ..errors import ValidationErrorWithMessageAsList as ValidationErrorWithMessageAsList
from .errors import (
    PIDSchemeNotSupportedError as PIDSchemeNotSupportedError,
    ProviderNotSupportedError as ProviderNotSupportedError,
)

class PIDManager:
    _providers: dict[str, dict[str, OAIPIDProvider | str]]
    _required_schemes: list[str]

    def __init__(
        self, providers: dict[str, dict[str, OAIPIDProvider | str]], required_schemes: list[str] | None = None
    ) -> None: ...
    def _get_provider(self, scheme: str, provider_name: str | None = None) -> OAIPIDProvider: ...
    def _get_providers(self, pids: dict[str, dict[str, str]]) -> list[tuple[OAIPIDProvider, dict[str, str]]]: ...
    def _validate_pids_schemes(self, pids: dict[str, dict[str, str]]) -> None: ...
    def _validate_identifiers(self, pids: dict[str, dict[str, str]], errors: list[dict[str, Any]]) -> None: ...
    def _validate_pids(
        self, pids: dict[str, dict[str, str]], record: Draft | Record, errors: list[dict[str, Any]]
    ) -> None: ...
    def validate(
        self,
        pids: dict[str, dict[str, str]],
        record: Draft | Record,
        errors: list[dict[str, Any]] | None = None,
        raise_errors: bool = False,
    ) -> None: ...
    def read(self, scheme: str, identifier: str, provider_name: str) -> PersistentIdentifier: ...
    def create(
        self, draft: RDMDraft, scheme: str, identifier: str | None = None, provider_name: str | None = None
    ) -> dict[str, str]: ...
    def create_all(
        self, draft: Draft | _Record, pids: dict[str, dict[str, str]] | None = None, schemes: set[str] | None = None
    ) -> dict[str, dict[str, str]]: ...
    def update(self, record: RDMRecord, scheme: str, url: str | None = None) -> None: ...
    def reserve(self, draft: RDMDraft, scheme: str, identifier: str, provider_name: str) -> None: ...
    def reserve_all(self, draft: Draft | _Record, pids: dict[str, dict[str, str]]) -> None: ...
    def register(self, record: RDMRecord | ChainObject, scheme: str, url: str) -> None: ...
    def discard(
        self,
        scheme: str,
        identifier: str,
        provider_name: str | None = None,
        soft_delete: bool = False,
        record: RDMRecord | None = None,
    ) -> None: ...
    def restore(
        self, scheme: str, identifier: str, provider_name: str | None = None, record: RDMRecord | None = None
    ) -> None: ...
    def restore_all(self, pids: dict[str, dict[str, str]], record: RDMRecord | None = None) -> None: ...
    def discard_all(
        self, pids: dict[str, dict[str, str]], soft_delete: bool = False, record: Draft | Record | None = None
    ) -> None: ...
    def validate_restriction_level(self, record: RDMDraft, **kwargs: Any) -> None: ...
    def create_and_reserve(self, record: _Record, **kwargs: Any) -> None: ...
