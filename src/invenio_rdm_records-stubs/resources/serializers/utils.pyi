# Written by rpte-stubs. Put changes into stubs.toml, not here. 739dc3c14c94d50d
from collections.abc import Sequence

from invenio_access.permissions import system_identity as system_identity
from invenio_i18n import lazy_gettext as _
from invenio_search.engine import dsl as dsl
from invenio_vocabularies.proxies import current_service as vocabulary_service

from .errors import VocabularyItemNotFoundError as VocabularyItemNotFoundError

def get_vocabulary_props(vocabulary: str, fields: list[str], id_: str) -> dict[str, str]: ...
def get_preferred_identifier(priority: Sequence[str], identifiers: list[dict[str, str]]) -> dict[str, str]: ...
def convert_size(size_bytes: int) -> str: ...
