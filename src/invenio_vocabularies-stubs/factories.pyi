# Written by rpte-stubs. Put changes into stubs.toml, not here. bdd8016edadad99f
from typing import Any

from invenio_records_resources.proxies import current_service_registry as current_service_registry
from invenio_vocabularies.contrib.names.services import NamesService

from .contrib.affiliations.datastreams import (
    DATASTREAM_CONFIG as affiliations_ds_config,
    DATASTREAM_CONFIG_EDMO as affiliations_edmo_ds_config,
    DATASTREAM_CONFIG_OPENAIRE as affiliations_openaire_ds_config,
)
from .contrib.awards.datastreams import (
    DATASTREAM_CONFIG as awards_ds_config,
    DATASTREAM_CONFIG_CORDIS as awards_cordis_ds_config,
)
from .contrib.funders.datastreams import DATASTREAM_CONFIG as funders_ds_config
from .contrib.names.datastreams import DATASTREAM_CONFIG as names_ds_config
from .contrib.subjects.datastreams import DATASTREAM_CONFIG as subjects_ds_config
from .contrib.subjects.euroscivoc.datastreams import DATASTREAM_CONFIG as euroscivoc_ds_config
from .contrib.subjects.gemet.datastreams import DATASTREAM_CONFIG as gemet_ds_config
from .contrib.subjects.nvs.datastreams import DATASTREAM_CONFIG as nvs_ds_config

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

    def get_service(self) -> Any: ...

class SubjectsVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Any: ...

class AwardsVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Any: ...

class AwardsCordisVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Any: ...

class AffiliationsVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Any: ...

class AffiliationsOpenAIREVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Any: ...

class AffiliationsEDMOVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Any: ...

class SubjectsEuroSciVocVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Any: ...

class SubjectsGEMETVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Any: ...

class SubjectsNVSVocabularyConfig(VocabularyConfig):
    config: _JSON | None
    vocabulary_name: str

    def get_service(self) -> Any: ...

def get_vocabulary_config(vocabulary: str) -> VocabularyConfig: ...
