# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ba415f01d5dd8c0
from typing import Any
from uuid import UUID

from flask_resources.parsers import MultiDictSchema as MultiDictSchema
from marshmallow import post_load, validates
from marshmallow.fields import Integer, String
from werkzeug.datastructures.structures import ImmutableMultiDict

class SearchRequestArgsSchema(MultiDictSchema):
    q: String
    suggest: String
    sort: String
    page: Integer
    size: Integer
    max_page_size: int | None

    @post_load(pass_original=True)
    def facets(
        self, data: dict[str, bool | int | str | UUID], original_data: ImmutableMultiDict | None = None, **kwargs: Any
    ) -> dict[str, Any]: ...
    @validates("size")
    def validate_max_page_size(self, value: int) -> None: ...
