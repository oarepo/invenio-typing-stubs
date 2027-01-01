# Written by rpte-stubs. Put changes into stubs.toml, not here. 023adb92698f9efb
from functools import partial
from typing import Self

from flask_principal import Identity
from invenio_records_resources.services.records.params import SuggestQueryParser as SuggestQueryParser
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Bool, MultiMatch

class FilteredSuggestQueryParser(SuggestQueryParser):
    filter_field: str | None

    @classmethod
    def factory(cls, filter_field: str | None = None, **extra_params: list[str]) -> partial[Self]: ...
    def __init__(
        self,
        identity: Identity | None = None,
        filter_field: str | None = None,
        extra_params: dict[str, list[str]] | None = None,
    ) -> None: ...
    def parse(self, query_str: str) -> MultiMatch | Bool: ...
    def extract_subtype_s(self, query_str: str) -> tuple[list[str], str]: ...
