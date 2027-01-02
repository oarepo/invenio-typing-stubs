# Written by rpte-stubs. Put changes into stubs.toml, not here. 8f402c8b4ed86221
from collections.abc import Iterable
from typing import Any

import idutils as idutils
from marshmallow import Schema, post_load, pre_load, validates_schema
from werkzeug.local import LocalProxy

from ..fields import SanitizedUnicode as SanitizedUnicode

type _JSON = dict[str, Any]

class IdentifierSchema(Schema):
    identifier: SanitizedUnicode
    scheme: SanitizedUnicode
    error_messages: dict[str, str]
    identifier_required: bool
    allowed_schemes: dict[str, _JSON] | LocalProxy[Any]

    def __init__(
        self, allowed_schemes: dict[str, _JSON] | LocalProxy[Any], identifier_required: bool = True, **kwargs: Any
    ) -> None: ...
    def _intersect_with_order(self, detected_schemes: Iterable[str]) -> str | None: ...
    @pre_load(pass_many=False)
    def load_scheme(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
    @validates_schema
    def validate_identifier(self, data: dict[str, Any], **kwargs: Any) -> None: ...
    @post_load
    def normalize_identifier(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
