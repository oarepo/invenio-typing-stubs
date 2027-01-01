# Written by rpte-stubs. Put changes into stubs.toml, not here. e35487a256cb7743
from collections.abc import Sequence
from typing import Any

from invenio_vocabularies.records.systemfields.pid import BaseVocabularyPIDFieldContext

from .vocabulary import VocabularyCF

class SubjectCF(VocabularyCF):
    field_keys: Sequence[str]
    pid_field: BaseVocabularyPIDFieldContext

    def __init__(self, **kwargs: Any) -> None: ...
    @property
    def mapping(self) -> dict[str, str | dict[str, dict[str, str]]]: ...

SUBJECT_FIELDS_UI: list[dict[str, Any]]
SUBJECT_FIELDS: set[SubjectCF]
