# Written by rpte-stubs. Put changes into stubs.toml, not here. 0e5a076fb13365cf
from collections.abc import Callable
from types import SimpleNamespace
from typing import Any

from _typeshed import Incomplete
from commonmeta.metadata import Metadata as _Metadata
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import SimpleSerializer as SimpleSerializer
from invenio_access.permissions import system_identity as system_identity
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.utils import ChainObject

from ....proxies import current_rdm_records_service as current_rdm_records_service

class CrossrefXMLSerializer(MarshmallowSerializer):
    is_parent: bool

    def __init__(
        self,
        is_parent: bool = False,
        **options: Callable[..., Incomplete] | dict[str, Any] | list[Any] | str | int | float | bool | None,
    ) -> None: ...
    def serialize_object(self, obj: dict[str, Any]) -> str: ...
    def dump_obj(self, record: dict[str, Any] | RDMRecord | ChainObject, url: str | None = None) -> str: ...
    def _with_file_entries(
        self, record: dict[str, Any] | RDMRecord | ChainObject | SimpleNamespace
    ) -> dict[str, Any] | RDMRecord | ChainObject | SimpleNamespace: ...
    def _add_version_relations(
        self, record: dict[str, Any] | RDMRecord | ChainObject | SimpleNamespace, metadata: _Metadata
    ) -> None: ...
