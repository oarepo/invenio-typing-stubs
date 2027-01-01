# Written by rpte-stubs. Put changes into stubs.toml, not here. 9e77e938349b21a3
from collections.abc import Callable, Mapping
from functools import partial
from re import Match
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_i18n import get_locale as get_locale, lazy_gettext as _
from invenio_records_resources.services import SearchOptions as SearchOptions
from invenio_records_resources.services.records.components import DataComponent as DataComponent
from invenio_records_resources.services.records.queryparser import (
    CompositeSuggestQueryParser as CompositeSuggestQueryParser,
)
from invenio_records_resources.services.records.queryparser.query import QueryParser

from ...services.components import PIDComponent as PIDComponent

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
