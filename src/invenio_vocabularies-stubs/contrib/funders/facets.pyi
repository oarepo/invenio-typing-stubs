# Written by rpte-stubs. Put changes into stubs.toml, not here. 1175f80bb39e0f11
from typing import Any

from ...services.facets import VocabularyLabels

class FundersLabels(VocabularyLabels):
    fields: tuple[str, ...]

    def __init__(
        self, vocabulary: str, cache: bool = True, cache_ttl: int = 3600, service_id: str | None = None
    ) -> None: ...
    def _vocab_to_label(self, vocab: dict[str, Any]) -> str: ...
