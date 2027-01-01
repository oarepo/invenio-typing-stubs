# Written by rpte-stubs. Put changes into stubs.toml, not here. e35ead973633d33a
from collections.abc import Callable, Mapping
from functools import partial
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_records_resources.services import SearchOptions
from invenio_records_resources.services.records.components import DataComponent, RelationsComponent
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.queryparser.query import QueryParser

from ...services.components import ModelPIDComponent

type _QueryParser = type[QueryParser] | partial[Any]

award_schemes: dict[str, dict[str, Callable[[str], bool] | LazyString]]
awards_openaire_funders_mapping: dict[str, str]
awards_ec_ror_id: str

class AwardsSearchOptions(SearchOptions):
    suggest_parser_cls: _QueryParser | None
    facets: Mapping[str, Facet]

service_components: list[type[DataComponent | RelationsComponent | ModelPIDComponent]]
