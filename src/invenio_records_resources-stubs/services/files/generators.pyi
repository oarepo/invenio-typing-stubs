# Written by rpte-stubs. Put changes into stubs.toml, not here. b87e60b26fefd5ed
from typing import Any

from invenio_records_permissions.generators import ConditionalGenerator, Generator, SameAs

type _Branch = _Permission | tuple[Generator, ...]
type _Permission = list[Generator] | SameAs

class IfTransferType(ConditionalGenerator):
    _transfer_type: str

    def __init__(
        self, transfer_type: str, then_: _Branch | Generator, else_: _Branch | Generator | None = None
    ) -> None: ...
    def _condition(self, **kwargs: Any) -> bool: ...
