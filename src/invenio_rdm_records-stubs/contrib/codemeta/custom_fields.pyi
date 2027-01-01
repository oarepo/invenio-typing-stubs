# Written by rpte-stubs. Put changes into stubs.toml, not here. 66e7ec6ee4df465f
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.custom_fields import KeywordCF as KeywordCF
from invenio_records_resources.services.records.facets import CFTermsFacet as CFTermsFacet
from invenio_vocabularies.services.custom_fields import VocabularyCF as VocabularyCF
from invenio_vocabularies.services.facets import VocabularyLabels as VocabularyLabels

CODEMETA_NAMESPACE: dict[str, str]
CODEMETA_CUSTOM_FIELDS: list[KeywordCF | VocabularyCF]
CODEMETA_CUSTOM_FIELDS_UI: dict[str, Any]
CODEMETA_FACETS: dict[str, dict[str, Any]]
