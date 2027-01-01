# Written by rpte-stubs. Put changes into stubs.toml, not here. d6e2012528fc32f3
from collections.abc import Callable
from typing import Any
from uuid import UUID

from _typeshed import Incomplete
from invenio_pidstore.fetchers import FetchedPID
from invenio_pidstore.models import PersistentIdentifier
from invenio_search import RecordsSearch
from lxml.etree import _Element
from opensearch_dsl.query import Exists, Term

def dublincore_etree(
    pid: FetchedPID | PersistentIdentifier,
    record: dict[str, Any],
    **serializer_kwargs: Callable[..., Incomplete] | dict[str, bool | int],
) -> _Element: ...
def marcxml_etree(pid: PersistentIdentifier, record: dict[str, dict[str, Any]]) -> _Element: ...
def dcat_etree(pid: PersistentIdentifier, record: dict[str, dict[str, Any]]) -> _Element: ...
def datacite_etree(pid: PersistentIdentifier, record: dict[str, dict[str, Any]]) -> _Element: ...
def oai_datacite_etree(pid: PersistentIdentifier, record: dict[str, dict[str, Any]]) -> _Element: ...
def oaiid_fetcher(record_uuid: str, data: dict[str, Any]) -> FetchedPID: ...
def getrecord_fetcher(record_id: UUID) -> dict[str, Any]: ...

class OAIRecordSearch(RecordsSearch):
    class Meta:
        default_filter: list[Exists | Term]

oai_marcxml_etree = marcxml_etree
oai_dcat = dcat_etree
