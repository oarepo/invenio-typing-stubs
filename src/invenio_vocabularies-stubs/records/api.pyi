# Written by rpte-stubs. Put changes into stubs.toml, not here. f0d127057919dfab
from builtins import type as _type
from typing import overload

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.dumpers import SearchDumper
from invenio_records.systemfields import ConstantField, RelatedModelField
from invenio_records_resources.records.api import Record
from invenio_records_resources.records.systemfields import IndexField, PIDField

from .models import VocabularyMetadata
from .systemfields import VocabularyPIDFieldContext

class _VocabularyPIDField(PIDField):
    @overload
    def __get__(self, record: None, owner: _type | None = None) -> VocabularyPIDFieldContext: ...
    @overload
    def __get__(self, record: object, owner: _type | None = None) -> PersistentIdentifier: ...

class Vocabulary(Record):
    model_cls: _type[VocabularyMetadata]
    schema: ConstantField
    index: IndexField
    metadata: None
    type: RelatedModelField
    pid: _VocabularyPIDField
    dumper: SearchDumper
