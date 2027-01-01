# Written by rpte-stubs. Put changes into stubs.toml, not here. 07202aa9bbb55320
from typing import Any, Self
from uuid import UUID

from invenio_pidstore.models import PIDStatus as PIDStatus
from invenio_pidstore.providers.base import BaseProvider as BaseProvider
from invenio_records_resources.records.api import Record
from invenio_vocabularies.records.api import Vocabulary

class VocabularyIdProvider(BaseProvider):
    @classmethod
    def create(
        cls,
        object_type: str | None = None,
        object_uuid: UUID | None = None,
        record: Vocabulary | None = None,
        **kwargs: Any,
    ) -> VocabularyIdProvider: ...

class CustomVocabularyPIDProvider(BaseProvider):
    pid_type: str | None

    @classmethod
    def create(
        cls,
        object_type: str | None = None,
        object_uuid: UUID | None = None,
        record: Record | None = None,
        **kwargs: Any,
    ) -> Self: ...

class PIDProviderFactory:
    @staticmethod
    def create(
        pid_type: str, base_cls: type[CustomVocabularyPIDProvider] = ...
    ) -> type[CustomVocabularyPIDProvider]: ...
