# Written by rpte-stubs. Put changes into stubs.toml, not here. 0955f99457b98627
from collections.abc import Callable
from typing import Any

from citeproc.source.json import CiteProcJSON
from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record
from invenio_records_rest.serializers.base import SerializerMixinInterface
from marshmallow.fields import String

from ..errors import StyleNotFoundRESTError as StyleNotFoundRESTError

class CiteprocSerializer(object):
    _default_style: str
    _default_locale: str
    _user_args: dict[str, String]
    _valid_formats: tuple[str, str]
    serializer: SerializerMixinInterface
    record_format: str

    def __init__(self, serializer: SerializerMixinInterface, record_format: str = "csl") -> None: ...
    @classmethod
    def _get_args(cls, **kwargs: Any) -> dict[str, str]: ...
    def _get_source(self, data: str) -> CiteProcJSON: ...
    def _clean_result(self, text: str) -> str: ...
    def serialize(
        self,
        pid: PersistentIdentifier,
        record: Record,
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> str: ...
