# Written by rpte-stubs. Put changes into stubs.toml, not here. 5c5532cb6deff59b
from collections.abc import Callable
from re import Match
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_vocabularies.datastreams.readers import BaseReader

from ...datastreams.writers import ServiceWriter
from ..common.ror.datastreams import RORTransformer

class FundersServiceWriter(ServiceWriter):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _entry_id(self, entry: dict[str, Any]) -> str: ...

class FundersRORTransformer(RORTransformer):
    def __init__(
        self,
        *args: Any,
        vocab_schemes: dict[str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString]] | None = None,
        funder_fundref_doi_prefix: str | None = None,
        **kwargs: Any,
    ) -> None: ...

VOCABULARIES_DATASTREAM_READERS: dict[str, type[BaseReader]]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[FundersServiceWriter]]
VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[FundersRORTransformer]]
DATASTREAM_CONFIG: dict[str, list[dict[str, Any]]]
