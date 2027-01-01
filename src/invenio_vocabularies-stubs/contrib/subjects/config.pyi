# Written by rpte-stubs. Put changes into stubs.toml, not here. 6fe33b17a0c54de2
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

subject_schemes: dict[str, dict[str, Callable[[str], Match[str] | None | bool] | LazyString | str]]
localized_title: str
gemet_file_url: str
euroscivoc_file_url: str
nvs_file_url: str

class SubjectsSearchOptions(SearchOptions):
    suggest_parser_cls: _QueryParser | None
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]

service_components: list[type[DataComponent | PIDComponent]]
