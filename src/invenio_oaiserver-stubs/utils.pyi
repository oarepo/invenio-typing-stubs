# Written by rpte-stubs. Put changes into stubs.toml, not here. f256f4c260161c97
from collections.abc import Callable
from datetime import datetime
from functools import lru_cache
from typing import Any
from uuid import UUID

from invenio_base.utils import obj_or_import_string as obj_or_import_string
from invenio_pidstore.fetchers import FetchedPID
from invenio_pidstore.models import PersistentIdentifier
from lxml.etree import _Element

from .proxies import current_oaiserver as current_oaiserver

ns: dict[str | None, str]
NS_EPRINTS: dict[None, str]
EPRINTS_SCHEMA_LOCATION: str
EPRINTS_SCHEMA_LOCATION_XSD: str
NS_OAI_IDENTIFIER: dict[None, str]
OAI_IDENTIFIER_SCHEMA_LOCATION: str
OAI_IDENTIFIER_SCHEMA_LOCATION_XSD: str
NS_FRIENDS: dict[None, str]
FRIENDS_SCHEMA_LOCATION: str
FRIENDS_SCHEMA_LOCATION_XSD: str

def _resolve_serializer_value(
    metadata_prefix: str, key: str, default: None = None
) -> Callable[[FetchedPID | PersistentIdentifier, dict[str, Any]], _Element | None] | None: ...
@lru_cache(maxsize=100)
def about_serializer(
    metadata_prefix: str,
) -> Callable[[FetchedPID | PersistentIdentifier, dict[str, Any]], _Element | None] | None: ...
@lru_cache(maxsize=100)
def serializer(metadata_prefix: str) -> Callable[[FetchedPID | PersistentIdentifier, dict[str, Any]], _Element]: ...
def dumps_etree(pid: FetchedPID | PersistentIdentifier, record: dict[str, Any], **kwargs: Any) -> _Element: ...
def datetime_to_datestamp(dt: datetime | str, day_granularity: bool = False) -> str: ...
def eprints_description(
    metadataPolicy: dict[str, str],
    dataPolicy: dict[str, str],
    submissionPolicy: dict[str, str] | None = None,
    content: dict[str, str] | None = None,
) -> bytes: ...
def oai_identifier_description(
    scheme: str, repositoryIdentifier: str, delimiter: str, sampleIdentifier: str
) -> bytes: ...
def friends_description(baseURLs: list[str]) -> bytes: ...
def sanitize_unicode(value: str) -> str: ...
def record_sets_fetcher(record: dict[str, Any]) -> list[str]: ...
def getrecord_fetcher(record_uuid: UUID) -> dict[str, Any]: ...
