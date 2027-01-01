# Written by rpte-stubs. Put changes into stubs.toml, not here. b3ff487cf4b243e9
from collections.abc import Callable, Mapping
from functools import partial
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_records_resources.services import SearchOptions
from invenio_records_resources.services.records.components import DataComponent
from invenio_records_resources.services.records.queryparser.query import QueryParser

from ...services.components import ModelPIDComponent

type _QueryParser = type[QueryParser] | partial[Any]

funder_schemes: dict[str, dict[str, Callable[[str], bool] | LazyString]]
funder_fundref_doi_prefix: str
localized_title: str

class FundersSearchOptions(SearchOptions):
    suggest_parser_cls: _QueryParser | None
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]

service_components: list[type[DataComponent | ModelPIDComponent]]
