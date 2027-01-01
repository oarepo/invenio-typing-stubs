# Written by rpte-stubs. Put changes into stubs.toml, not here. edd58b434a9621eb
from collections.abc import Callable
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record
from invenio_rest.serializer import BaseSchema, MarshmalDict

from ..schemas import RecordSchemaJSONV1 as RecordSchemaJSONV1
from .base import TransformerMixinInterface as TransformerMixinInterface

class MarshmallowMixin(TransformerMixinInterface):
    schema_class: type[BaseSchema]

    def __init__(self, schema_class: type[BaseSchema] = ..., **kwargs: Any) -> None: ...
    def dump(self, obj: dict[str, Any], context: dict[str, Any] | None = None) -> MarshmalDict: ...
    def transform_record(
        self,
        pid: PersistentIdentifier,
        record: Record,
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> MarshmalDict: ...
    def transform_search_hit(
        self,
        pid: PersistentIdentifier,
        record_hit: dict[str, Any],
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> MarshmalDict: ...

MarshmallowSerializer = MarshmallowMixin
