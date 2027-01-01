# Written by rpte-stubs. Put changes into stubs.toml, not here. cf27c8785a8dfa1a
from collections.abc import Callable
from datetime import datetime
from typing import Any

from _typeshed import Incomplete
from invenio_i18n import gettext as _
from invenio_rest.serializer import BaseSchema as BaseSchema
from marshmallow import validates_schema
from marshmallow.fields import DateTime as _DateTime, String

from .resumption_token import ResumptionTokenSchema as ResumptionTokenSchema

def validate_metadata_prefix(value: str, **kwargs: Any) -> None: ...

class DateTime(_DateTime):
    def from_iso_permissive(datestring, use_dateutil: bool = True) -> datetime: ...

    DATEFORMAT_DESERIALIZATION_FUNCS: dict[str, Callable[[str], datetime]]
    DATEFORMAT_SERIALIZATION_FUNCS: dict[str, Callable[[datetime], str]]
    DESERIALIZATION_FUNCS: dict[str, Callable[[str], datetime]]
    SERIALIZATION_FUNCS: dict[str, Callable[[datetime], str | float]]

class OAISchema(BaseSchema):
    verb: String

    class Meta:
        strict: bool

    @validates_schema
    def validate_verb_and_dates(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class Verbs(object):
    class GetRecord(OAISchema):
        identifier: String
        metadataPrefix: String

    class GetMetadata(OAISchema):
        identifier: String
        metadataPrefix: String

    class Identify(OAISchema): ...

    class ListIdentifiers(OAISchema):
        from_: DateTime
        until: DateTime
        set: String
        metadataPrefix: String

    class ListMetadataFormats(OAISchema):
        identifier: String

    class ListRecords(ListIdentifiers): ...
    class ListSets(OAISchema): ...

class ResumptionVerbs(Verbs):
    class ListIdentifiers(OAISchema, ResumptionTokenSchema): ...
    class ListRecords(OAISchema, ResumptionTokenSchema): ...
    class ListSets(OAISchema, ResumptionTokenSchema): ...

def check_extra_params_in_request(verb: OAISchema) -> None: ...
def make_request_validator(request: Incomplete) -> OAISchema: ...
