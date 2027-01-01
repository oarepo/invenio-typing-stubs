# Written by rpte-stubs. Put changes into stubs.toml, not here. 73ee098580c86e5a
from collections.abc import Callable
from re import Match
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_vocabularies.datastreams.readers import BaseReader

from ...datastreams import StreamEntry as StreamEntry
from ...datastreams.errors import TransformerError as TransformerError
from ...datastreams.transformers import BaseTransformer as BaseTransformer
from ...datastreams.writers import ServiceWriter as ServiceWriter
from ..affiliations.config import affiliation_edmo_country_mappings as affiliation_edmo_country_mappings
from ..common.ror.datastreams import RORTransformer as RORTransformer

class AffiliationsServiceWriter(ServiceWriter):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _entry_id(self, entry: dict[str, Any]) -> str: ...

class AffiliationsRORTransformer(RORTransformer):
    def __init__(
        self,
        *args: Any,
        vocab_schemes: dict[str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString]] | None = None,
        funder_fundref_doi_prefix: str | None = None,
        **kwargs: Any,
    ) -> None: ...

class OpenAIREOrganizationTransformer(BaseTransformer):
    def apply(self, stream_entry: StreamEntry, **kwargs: Any) -> StreamEntry: ...

class OpenAIREAffiliationsServiceWriter(ServiceWriter):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _entry_id(self, entry: dict[str, Any]) -> str: ...
    def _do_update(self, entry: dict[str, Any]) -> StreamEntry: ...

class EDMOOrganizationTransformer(BaseTransformer):
    def apply(self, stream_entry: StreamEntry, **kwargs: Any) -> StreamEntry: ...

VOCABULARIES_DATASTREAM_READERS: dict[str, type[BaseReader]]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[AffiliationsServiceWriter | OpenAIREAffiliationsServiceWriter]]
VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[
    str, type[AffiliationsRORTransformer | EDMOOrganizationTransformer | OpenAIREOrganizationTransformer]
]
DATASTREAM_CONFIG: dict[str, list[dict[str, Any]]]
DATASTREAM_CONFIG_OPENAIRE: dict[str, list[dict[str, Any]]]
DATASTREAM_CONFIG_EDMO: dict[str, list[dict[str, Any]]]
