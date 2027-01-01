# Written by rpte-stubs. Put changes into stubs.toml, not here. 26903283790d7fac
from typing import Any, Never

from invenio_vocabularies.contrib.names.services import NamesService

type _JSON = dict[str, Any]

class VocabularyConfig:
    config: _JSON | None
    vocabulary_name: str | None

    def get_config(self, filepath: str | None = None, origin: str | None = None) -> dict[str, list[dict[str, Any]]]: ...
    def get_service(self) -> NamesService: ...

class NamesVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

class FundersVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Never: ...

class SubjectsVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Never: ...

class AwardsVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Never: ...

class AwardsCordisVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Never: ...

class AffiliationsVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Never: ...

class AffiliationsOpenAIREVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Never: ...

class AffiliationsEDMOVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Never: ...

class SubjectsEuroSciVocVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Never: ...

class SubjectsGEMETVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Never: ...

class SubjectsNVSVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Never: ...

def get_vocabulary_config(vocabulary: str) -> VocabularyConfig: ...
