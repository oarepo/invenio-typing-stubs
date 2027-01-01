# Written by rpte-stubs. Put changes into stubs.toml, not here. 4179b6e19d5c447b
from typing import Any

from marshmallow.fields import Method
from marshmallow.utils import _Missing

from ..schemaorg.schema import SchemaorgSchema

type _JSON = dict[str, Any]

class CodemetaSchema(SchemaorgSchema):
    identifier: Method
    context: dict[Any, Any]
    funding: Method
    embargoDate: Method

    def get_funding(self, obj: _JSON) -> _Missing: ...
    def get_embargo_date(self, obj: _JSON) -> _Missing: ...
