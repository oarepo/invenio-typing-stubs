# Written by rpte-stubs. Put changes into stubs.toml, not here. 44c833a887d74b9a
from typing import Any

from marshmallow import Schema
from marshmallow.fields import Integer, List, String
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode

def validate_search_query(query: str) -> None: ...

class SlugField(SanitizedUnicode):
    def __init__(self, **kwargs: Any) -> None: ...

class CollectionTreeSchema(Schema):
    slug: SlugField
    title: SanitizedUnicode
    order: Integer
    id: Integer
    namespace_id: String

class CollectionSchema(Schema):
    slug: SlugField
    title: SanitizedUnicode
    depth: Integer
    order: Integer
    id: Integer
    num_records: Integer
    search_query: String

class ReorderItemSchema(Schema):
    slug: String
    order: Integer

class BatchReorderSchema(Schema):
    order: List
