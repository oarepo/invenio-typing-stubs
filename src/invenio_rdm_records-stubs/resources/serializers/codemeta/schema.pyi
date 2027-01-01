# Written by rpte-stubs. Put changes into stubs.toml, not here. e78e9edca8e91df9
from typing import Any

from invenio_records.dictutils import dict_lookup as dict_lookup
from marshmallow.fields import Method
from marshmallow.utils import _Missing

from ..schemaorg.schema import SchemaorgSchema as SchemaorgSchema

type _JSON = dict[str, Any]

class CodemetaSchema(SchemaorgSchema):
    identifier: Method
    context: dict[Any, Any]
    funding: Method
    embargoDate: Method

    def get_funding(self, obj: _JSON) -> _Missing: ...
    def get_embargo_date(self, obj: _JSON) -> _Missing: ...
