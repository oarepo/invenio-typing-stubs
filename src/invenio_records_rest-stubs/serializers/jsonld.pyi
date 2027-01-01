# Written by rpte-stubs. Put changes into stubs.toml, not here. d3091f9d7947af4a
from collections.abc import Callable
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record
from invenio_rest.serializer import MarshmalDict

from .base import TransformerMixinInterface
from .json import JSONSerializer

class JSONLDTransformerMixin(TransformerMixinInterface):
    context: dict[str, dict[str, str]]

    def __init__(self, context: dict[str, dict[str, str]], expanded: bool = True, **kwargs: Any) -> None: ...
    @property
    def expanded(self) -> bool: ...
    def transform_jsonld(self, obj: MarshmalDict) -> dict[str, Any]: ...
    def transform_record(
        self,
        pid: PersistentIdentifier,
        record: Record,
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...
    def transform_search_hit(
        self,
        pid: PersistentIdentifier,
        record_hit: dict[str, Any],
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...

class JSONLDSerializer(JSONLDTransformerMixin, JSONSerializer): ...
