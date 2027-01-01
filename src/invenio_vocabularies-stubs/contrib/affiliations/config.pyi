# Written by rpte-stubs. Put changes into stubs.toml, not here. 52520405096e6e0d
from collections.abc import Callable, Mapping
from functools import partial
from re import Match
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_records_resources.services import SearchOptions
from invenio_records_resources.services.records.components import DataComponent
from invenio_records_resources.services.records.queryparser.query import QueryParser

from ...services.components import PIDComponent

type _QueryParser = type[QueryParser] | partial[Any]

affiliation_schemes: dict[str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString]]
affiliation_edmo_country_mappings: dict[str, str]
localized_title: str

class AffiliationsSearchOptions(SearchOptions):
    suggest_parser_cls: _QueryParser | None
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]

service_components: list[type[DataComponent | PIDComponent]]
