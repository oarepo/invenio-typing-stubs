# Written by rpte-stubs. Put changes into stubs.toml, not here. 5418ab3af2646144
from typing import Any

from flask_principal import AnonymousIdentity as AnonymousIdentity
from invenio_cache.decorators import cached_with_expiration as cached_with_expiration
from invenio_i18n.ext import current_i18n as current_i18n
from invenio_records_resources.proxies import current_service_registry as current_service_registry
from invenio_records_resources.services.errors import FacetNotFoundError as FacetNotFoundError
from marshmallow_utils.fields.babel import gettext_from_dict as gettext_from_dict
from speaklater import _LazyString
from werkzeug.local import LocalProxy

from ..proxies import current_service as current_service

def get_service(service_id: str | None) -> LocalProxy: ...
def get_vocabs(service_id: str | None, type: str, fields: tuple[str, str], ids: list[str]) -> list[dict[str, Any]]: ...
def get_cached_vocab(service_id: str | None, type: str, fields: tuple[str, str], id_: str) -> dict[str, Any]: ...
def lazy_get_label(vocab_item: dict[str, str]) -> _LazyString: ...

class VocabularyLabels:
    vocabulary: str
    cache: bool
    cache_ttl: int
    fields: tuple[str, ...]
    service_id: str | None
    id_field: str

    def __init__(
        self,
        vocabulary: str,
        cache: bool = True,
        cache_ttl: int = 3600,
        service_id: str | None = None,
        id_field: str = "id",
    ) -> None: ...
    def _vocab_to_label(self, vocab: dict[str, Any]) -> _LazyString: ...
    def __call__(self, ids: list[str]) -> dict[str, _LazyString]: ...
