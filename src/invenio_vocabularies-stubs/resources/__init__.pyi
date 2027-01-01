# Written by rpte-stubs. Put changes into stubs.toml, not here. 595ab37ff49c3649
from invenio_vocabularies.resources.schema import L10NString, VocabularyL10Schema

from .config import VocabulariesResourceConfig, VocabularyTypeResourceConfig
from .resource import VocabulariesAdminResource, VocabulariesResource

__all__ = (
    "VocabularyL10Schema",
    "L10NString",
    "VocabulariesResourceConfig",
    "VocabularyTypeResourceConfig",
    "VocabulariesAdminResource",
    "VocabulariesResource",
)
