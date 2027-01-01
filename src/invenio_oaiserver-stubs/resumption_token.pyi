# Written by rpte-stubs. Put changes into stubs.toml, not here. 2eff24d9e413c6ef
from collections.abc import Sequence, Set
from typing import Any

from flask_sqlalchemy.pagination import QueryPagination
from invenio_oaiserver.query import _Pagination
from invenio_oaiserver.verbs import Verbs
from invenio_rest.serializer import BaseSchema as BaseSchema, MarshmalDict
from marshmallow import fields
from webargs.multidictproxy import MultiDictProxy

def _schema_from_verb(verb: str, partial: bool = False) -> Verbs.ListIdentifiers | Verbs.ListSets: ...
def serialize(pagination: QueryPagination | _Pagination, **kwargs: Any) -> str: ...

class ResumptionToken(fields.Field):
    def _deserialize(
        self, value: Any, attr: str | None, data: Any, **kwargs: Any
    ) -> dict[str, float | int | MarshmalDict | str]: ...

class ResumptionTokenSchema(BaseSchema):
    resumptionToken: ResumptionToken

    def load(
        self,
        data: MultiDictProxy,
        many: bool | None = None,
        partial: bool | Sequence[str] | Set[str] | None = None,
        **kwargs: Any,
    ) -> MarshmalDict: ...
