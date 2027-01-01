# Written by rpte-stubs. Put changes into stubs.toml, not here. e095c5fc9979a6e4
from collections.abc import Callable, Mapping
from functools import partial
from re import Match
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services import SearchOptions as SearchOptions
from invenio_records_resources.services.records.components import (
    DataComponent as DataComponent,
    RelationsComponent as RelationsComponent,
)
from invenio_records_resources.services.records.queryparser import (
    CompositeSuggestQueryParser as CompositeSuggestQueryParser,
)
from invenio_records_resources.services.records.queryparser.query import QueryParser

from ...services.components import PIDComponent as PIDComponent
from .components import InternalIDComponent as InternalIDComponent

type _QueryParser = type[QueryParser] | partial[Any]

names_schemes: dict[str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString | str]]

class NamesSearchOptions(SearchOptions):
    suggest_parser_cls: _QueryParser | None
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]

service_components: list[type[DataComponent | RelationsComponent | InternalIDComponent | PIDComponent]]
