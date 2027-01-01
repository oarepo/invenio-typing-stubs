# Written by rpte-stubs. Put changes into stubs.toml, not here. dc17737582792300
from typing import Any

from ...services.facets import VocabularyLabels

class AffiliationsLabels(VocabularyLabels):
    fields: tuple[str, str]

    def __init__(
        self, vocabulary: str, cache: bool = True, cache_ttl: int = 3600, service_id: str | None = None
    ) -> None: ...
    def _vocab_to_label(self, vocab: dict[str, Any]) -> str: ...
