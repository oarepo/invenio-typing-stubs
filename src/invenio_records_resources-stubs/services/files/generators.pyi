# Written by rpte-stubs. Put changes into stubs.toml, not here. b3a16f0a70c115c2
from collections.abc import Iterable
from typing import Any

from invenio_records_permissions.generators import ConditionalGenerator as ConditionalGenerator, Generator

type _Branch = Iterable[Generator]

class IfTransferType(ConditionalGenerator):
    _transfer_type: str

    def __init__(
        self, transfer_type: str, then_: _Branch | Generator, else_: _Branch | Generator | None = None
    ) -> None: ...
    def _condition(self, **kwargs: Any) -> bool: ...
