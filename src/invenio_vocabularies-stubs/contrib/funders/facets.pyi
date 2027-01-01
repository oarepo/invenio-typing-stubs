# Written by rpte-stubs. Put changes into stubs.toml, not here. dc708d9efead39d3
from typing import Any

from ...services.facets import VocabularyLabels as VocabularyLabels, lazy_get_label as lazy_get_label

class FundersLabels(VocabularyLabels):
    fields: tuple[str, ...]

    def __init__(
        self, vocabulary: str, cache: bool = True, cache_ttl: int = 3600, service_id: str | None = None
    ) -> None: ...
    def _vocab_to_label(self, vocab: dict[str, Any]) -> str: ...
