# Written by rpte-stubs. Put changes into stubs.toml, not here. 64bd4eacdfa0ae6c
from collections.abc import Iterable
from datetime import datetime
from re import Pattern
from typing import Any

from flask_sqlalchemy.pagination import QueryPagination
from invenio_oaiserver.percolator import sets_search_all as sets_search_all
from invenio_oaiserver.query import _Pagination
from lxml.etree import _Element, _ElementTree

from .models import OAISet as OAISet
from .provider import OAIIDProvider as OAIIDProvider
from .proxies import current_oaiserver as current_oaiserver
from .query import get_records as get_records
from .resumption_token import serialize as serialize
from .utils import (
    about_serializer as about_serializer,
    datetime_to_datestamp as datetime_to_datestamp,
    sanitize_unicode as sanitize_unicode,
    serializer as serializer,
)

NS_OAIPMH: str
NS_OAIPMH_XSD: str
NS_XSI: str
NS_OAIDC: str
NS_DC: str
NSMAP: dict[None, str]
NSMAP_DESCRIPTION: dict[str, str]
DATETIME_FORMATS: dict[str, str]
XML_INVALID_CHARS: Pattern

def envelope(**kwargs: Any) -> tuple[_ElementTree, _Element]: ...
def error(errors: Iterable[tuple[str, str]]) -> _ElementTree: ...
def verb(**kwargs: Any) -> tuple[_ElementTree, _Element]: ...
def identify(**kwargs: Any) -> _ElementTree: ...
def resumption_token(parent: _Element, pagination: QueryPagination | _Pagination, **kwargs: Any) -> None: ...
def listsets(**kwargs: Any) -> _ElementTree: ...
def listmetadataformats(**kwargs: Any) -> _ElementTree: ...
def header(
    parent: _Element, identifier: str, datestamp: datetime | str, sets: list[str] | None = None, deleted: bool = False
) -> _Element: ...
def getrecord(**kwargs: Any) -> _ElementTree: ...
def listidentifiers(**kwargs: Any) -> _ElementTree: ...
def listrecords(**kwargs: Any) -> _ElementTree: ...
