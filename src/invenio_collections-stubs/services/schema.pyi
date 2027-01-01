# Written by rpte-stubs. Put changes into stubs.toml, not here. baa1660b94557dc3
from typing import Any

from marshmallow import Schema
from marshmallow.fields import Integer, List, String
from marshmallow_utils.fields import SanitizedUnicode
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

def validate_search_query(query: str) -> None: ...

class SlugField(SanitizedUnicode):
    def __init__(self, **kwargs: Any) -> None: ...

class CollectionTreeSchema(Schema):
    slug: SlugField
    title: _SanitizedUnicode
    order: Integer
    id: Integer
    namespace_id: String

class CollectionSchema(Schema):
    slug: SlugField
    title: _SanitizedUnicode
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
