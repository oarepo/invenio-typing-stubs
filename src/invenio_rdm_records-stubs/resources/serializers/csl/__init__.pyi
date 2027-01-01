# Written by rpte-stubs. Put changes into stubs.toml, not here. 801772d3cae83aea
from collections.abc import Callable
from typing import Any

from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import JSONSerializer as JSONSerializer
from marshmallow.fields import String

from ....contrib.imprint.processors import ImprintCSLDumper as ImprintCSLDumper
from ....contrib.journal.processors import JournalCSLDumper as JournalCSLDumper
from ....contrib.meeting.processors import MeetingCSLDumper as MeetingCSLDumper
from .schema import CSLJSONSchema as CSLJSONSchema

class CSLJSONSerializer(MarshmallowSerializer):
    def __init__(self, **options: dict[str, bool | int]) -> None: ...

def get_citation_string(json: dict[str, Any], id: str, style: str, locale: str) -> str: ...
def get_style_location(style: str) -> str: ...

class StringCitationSerializer(MarshmallowSerializer):
    _default_style: str
    _default_locale: str
    _user_args: dict[str, String]
    _valid_formats: tuple[str, str]
    url_args_retriever: Callable[[], tuple[str | None, str | None]] | tuple[str, str]

    def __init__(
        self,
        url_args_retriever: Callable[[], tuple[str | None, str | None]] | tuple[str, str],
        **options: dict[str, bool | int],
    ) -> None: ...
    def serialize_object(self, record: dict[str, Any]) -> str: ...
    def serialize_object_list(self, records: dict[str, Any]) -> str: ...
