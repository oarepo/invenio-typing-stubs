# Written by rpte-stubs. Put changes into stubs.toml, not here. 34bfa88fbcf19053
from collections.abc import Callable
from typing import Any
from uuid import UUID

from _typeshed import Incomplete
from invenio_pidstore.errors import (
    PersistentIdentifierError as PersistentIdentifierError,
    PIDDoesNotExistError as PIDDoesNotExistError,
)
from invenio_pidstore.fetchers import FetchedPID as FetchedPID
from invenio_pidstore.models import PersistentIdentifier as PersistentIdentifier
from invenio_records_resources.services.errors import PermissionDenied as PermissionDenied
from invenio_search import RecordsSearch as RecordsSearch
from invenio_search.engine import dsl as dsl
from lxml.etree import _Element
from opensearch_dsl.query import Exists, Term

from .proxies import (
    current_rdm_records as current_rdm_records,
    current_rdm_records_service as current_rdm_records_service,
)
from .resources.serializers.datacite import DataCite45XMLSerializer as DataCite45XMLSerializer
from .resources.serializers.dcat import DCATSerializer as DCATSerializer
from .resources.serializers.dublincore import DublinCoreXMLSerializer as DublinCoreXMLSerializer
from .resources.serializers.marcxml import MARCXMLSerializer as MARCXMLSerializer
from .services.pids.providers.oai import OAIPIDProvider as OAIPIDProvider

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
