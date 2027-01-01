# Written by rpte-stubs. Put changes into stubs.toml, not here. 916aa5f58e102cd7
from collections.abc import Callable
from re import Match, Pattern
from typing import Any

from _typeshed import Incomplete
from flask_babel.speaklater import LazyString
from idutils import (
    is_doi as is_doi,
    is_gnd as is_gnd,
    is_isni as is_isni,
    is_orcid as is_orcid,
    is_ror as is_ror,
    is_url as is_url,
)
from invenio_i18n import lazy_gettext as _
from invenio_vocabularies.datastreams.readers import BaseReader

from .datastreams.readers import (
    CSVReader as CSVReader,
    GzipReader as GzipReader,
    JsonLinesReader as JsonLinesReader,
    JsonReader as JsonReader,
    OAIPMHReader as OAIPMHReader,
    RDFReader as RDFReader,
    SimpleHTTPReader as SimpleHTTPReader,
    SPARQLReader as SPARQLReader,
    TarReader as TarReader,
    XMLReader as XMLReader,
    YamlReader as YamlReader,
    ZipReader as ZipReader,
)
from .datastreams.transformers import XMLTransformer as XMLTransformer
from .datastreams.writers import AsyncWriter as AsyncWriter, ServiceWriter as ServiceWriter, YamlWriter as YamlWriter
from .resources import VocabulariesResourceConfig as VocabulariesResourceConfig
from .services.config import VocabulariesServiceConfig as VocabulariesServiceConfig

VOCABULARIES_RESOURCE_CONFIG = VocabulariesResourceConfig
VOCABULARIES_SERVICE_CONFIG = VocabulariesServiceConfig

VOCABULARIES_IDENTIFIER_SCHEMES: dict[str, dict[str, Callable[[str], bool] | LazyString]]
edmo_regexp: Pattern

def is_pic(val: str) -> bool: ...
def is_edmo(val: str) -> Match: ...

VOCABULARIES_AFFILIATION_SCHEMES: dict[str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString]]
VOCABULARIES_FUNDER_SCHEMES: dict[str, dict[str, Callable[[str], bool] | LazyString]]
VOCABULARIES_FUNDER_DOI_PREFIX: str
VOCABULARIES_AWARD_SCHEMES: dict[str, dict[str, Callable[[str], bool] | LazyString]]
VOCABULARIES_AWARDS_OPENAIRE_FUNDERS: dict[str, str]
VOCABULARIES_AWARDS_EC_ROR_ID: str
VOCABULARIES_AWARDS_PIC_MAPPING_SOURCE: str
VOCABULARIES_AWARDS_OPENAIRE_FILTERS: list[Incomplete]
VOCABULARIES_AWARDS_CORDIS_INSERT: bool
VOCABULARIES_AWARDS_CORDIS_UPDATE: bool
VOCABULARIES_NAMES_SCHEMES: dict[str, dict[str, Callable[[str], bool] | LazyString | str]]
VOCABULARIES_SUBJECTS_SCHEMES: dict[str, dict[str, Callable[[str], bool] | LazyString | str]]
VOCABULARIES_CUSTOM_VOCABULARY_TYPES: list[str]
VOCABULARIES_DATASTREAM_READERS: dict[str, type[BaseReader]]
VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[XMLTransformer]]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[AsyncWriter | ServiceWriter | YamlWriter]]
VOCABULARIES_TYPES_SORT_OPTIONS: dict[str, dict[str, Any]]
VOCABULARIES_TYPES_SEARCH: dict[str, list[str]]
VOCABULARIES_SUBJECTS_EUROSCIVOC_FILE_URL: str
VOCABULARIES_SUBJECTS_GEMET_FILE_URL: str
VOCABULARIES_SUBJECTS_NVS_FILE_URL: str
VOCABULARIES_AFFILIATIONS_EDMO_COUNTRY_MAPPING: dict[str, str]
VOCABULARIES_ORCID_ACCESS_KEY: str
VOCABULARIES_ORCID_SECRET_KEY: str
VOCABULARIES_ORCID_SUMMARIES_BUCKET: str
VOCABULARIES_ORCID_LAMBDA_BUCKET: str
VOCABULARIES_ORCID_SYNC_MAX_WORKERS: int
VOCABULARIES_ORCID_SYNC_SINCE: dict[str, int]
VOCABULARIES_ORCID_ORG_IDS_MAPPING_PATH: str | None
