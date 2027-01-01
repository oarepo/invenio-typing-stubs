# Written by rpte-stubs. Put changes into stubs.toml, not here. 473aae8489a92cd9
from collections.abc import Sequence
from typing import Any

from flask_principal import Identity
from invenio_records_resources.records.systemfields import (
    PIDListRelation as PIDListRelation,
    PIDRelation as PIDRelation,
)
from invenio_records_resources.services.custom_fields.base import BaseCF as BaseCF
from invenio_vocabularies.contrib.subjects.schema import SubjectRelationSchema
from invenio_vocabularies.records.systemfields.pid import VocabularyPIDFieldContext
from marshmallow.fields import Nested
from marshmallow.schema import Schema

from ...proxies import current_service as current_service
from ...records.api import Vocabulary as Vocabulary
from ...resources.serializer import VocabularyL10NItemSchema as VocabularyL10NItemSchema
from ...services.schema import VocabularyRelationSchema as VocabularyRelationSchema

class VocabularyCF(BaseCF):
    field_keys: Sequence[str]
    relation_cls: type[PIDRelation]
    vocabulary_id: str
    dump_options: bool
    multiple: bool
    sort_by: str | None
    schema: type[SubjectRelationSchema | VocabularyRelationSchema]
    ui_schema: type[SubjectRelationSchema | VocabularyL10NItemSchema]
    pid_field: VocabularyPIDFieldContext

    def __init__(
        self,
        name: str,
        vocabulary_id: str,
        multiple: bool = False,
        dump_options: bool = True,
        sort_by: str | None = None,
        schema: type[Schema] = ...,
        ui_schema: type[Schema] = ...,
        **kwargs: Any,
    ) -> None: ...
    @property
    def mapping(self) -> dict[str, Any]: ...
    @property
    def field(self) -> Nested: ...
    @property
    def ui_field(self) -> Nested: ...
    def options(self, identity: Identity) -> list[dict[str, Any]]: ...
