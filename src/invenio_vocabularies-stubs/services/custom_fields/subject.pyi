# Written by rpte-stubs. Put changes into stubs.toml, not here. 8c2021d1bb204779
from collections.abc import Sequence
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_vocabularies.records.systemfields.pid import BaseVocabularyPIDFieldContext

from ...contrib.subjects.api import Subject as Subject
from ...contrib.subjects.schema import SubjectRelationSchema as SubjectRelationSchema
from .vocabulary import VocabularyCF as VocabularyCF

class SubjectCF(VocabularyCF):
    field_keys: Sequence[str]
    pid_field: BaseVocabularyPIDFieldContext

    def __init__(self, **kwargs: Any) -> None: ...
    @property
    def mapping(self) -> dict[str, str | dict[str, dict[str, str]]]: ...

SUBJECT_FIELDS_UI: list[dict[str, Any]]
SUBJECT_FIELDS: set[SubjectCF]
