# Written by rpte-stubs. Put changes into stubs.toml, not here. 92fd9f194409cf40
from builtins import type as _type
from typing import overload

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.dumpers.indexedat import IndexedAtDumperExt as IndexedAtDumperExt
from invenio_records.systemfields import ConstantField as ConstantField, RelatedModelField as RelatedModelField
from invenio_records_resources.records.api import Record as Record
from invenio_records_resources.records.systemfields import IndexField as IndexField, PIDField as PIDField

from .models import VocabularyMetadata as VocabularyMetadata, VocabularyType as VocabularyType
from .pidprovider import VocabularyIdProvider as VocabularyIdProvider
from .systemfields import VocabularyPIDFieldContext as VocabularyPIDFieldContext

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
