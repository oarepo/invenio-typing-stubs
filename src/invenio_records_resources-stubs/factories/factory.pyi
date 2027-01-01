# Written by rpte-stubs. Put changes into stubs.toml, not here. dda839f57e7bdc2d
from collections.abc import Sequence
from typing import Any

from flask_resources.responses import ResponseHandler
from invenio_db import db as db
from invenio_pidstore.providers.base import BaseProvider
from invenio_pidstore.providers.recordid_v2 import RecordIdProviderV2 as RecordIdProviderV2
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.models import RecordMetadataBase as RecordMetadataBase
from invenio_records.systemfields import ConstantField as ConstantField
from invenio_records.systemfields.base import SystemField
from invenio_records.systemfields.model import ModelField
from invenio_records.systemfields.relations.field import RelationsField
from invenio_records_permissions import RecordPermissionPolicy as RecordPermissionPolicy
from invenio_records_resources.records.api import Record as Record
from invenio_records_resources.records.systemfields import IndexField as IndexField, PIDField as PIDField
from invenio_records_resources.records.systemfields.pid import ModelPIDField, PIDFieldContext as PIDFieldContext
from invenio_records_resources.resources import (
    RecordResource as RecordResource,
    RecordResourceConfig as RecordResourceConfig,
)
from invenio_records_resources.services import (
    RecordService as RecordService,
    RecordServiceConfig as RecordServiceConfig,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.records import (
    RecordEndpointLink as RecordEndpointLink,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.records.components.base import ServiceComponent
from invenio_records_resources.services.records.config import SearchOptions as SearchOptions
from invenio_records_resources.services.records.schema import BaseRecordSchema
from sqlalchemy.sql.schema import Column

class _RecordWithModelPID(Record):
    pid: ModelPIDField
    index: IndexField

class _RecordWithPID(Record):
    pid: PIDField
    index: IndexField

class RecordTypeFactory(object):
    model_cls: type[Any]
    record_cls: type[Any]
    resource_cls: type[RecordResource]
    resource_config_cls: type[RecordResourceConfig]
    service_config_cls: type[RecordServiceConfig]
    service_cls: type[RecordService]
    _schema_path_template: str
    _index_name_template: str
    record_type_name: str
    record_name_lower: str
    name_plural: str
    pid_field_cls: type[ModelPIDField | PIDField]
    pid_field_kwargs: dict[str, bool | str | type[BaseProvider | PIDFieldContext]]
    schema_version: str
    record_dumper: SearchDumper
    record_relations: RelationsField | None
    schema_path: str
    index_name: str
    search_alias: str
    model_cls_attrs: dict[str, Column]
    record_cls_attrs: dict[str, ModelField]
    resource_cls_attrs: dict[str, dict[str, ResponseHandler]]
    endpoint_route: str
    service_id: str
    service_schema: type[BaseRecordSchema]
    search_options: type[SearchOptions]
    service_components: list[type[ServiceComponent]]
    permission_policy_cls: type[RecordPermissionPolicy]

    def __init__(
        self,
        record_type_name: str,
        service_schema: type[BaseRecordSchema],
        schema_version: str = "1.0.0",
        endpoint_route: str | None = None,
        record_dumper: SearchDumper | None = None,
        record_relations: RelationsField | None = None,
        schema_path: str | None = None,
        index_name: str | None = None,
        search_alias: str | None = None,
        search_options: type[SearchOptions] | None = None,
        service_components: Sequence[type[BaseServiceComponent]] | None = None,
        permission_policy_cls: type[RecordPermissionPolicy] | None = None,
        pid_field_cls: type[SystemField] = ...,
        pid_field_kwargs: dict[str, bool | str | type[BaseProvider | PIDFieldContext]] | None = None,
        model_cls_attrs: dict[str, Column] | None = None,
        record_cls_attrs: dict[str, ModelField] | None = None,
        resource_cls_attrs: dict[str, dict[str, ResponseHandler]] | None = None,
        service_id: str | None = None,
    ) -> None: ...
    def _build_schema_path(self, optional_schema_path: str) -> str: ...
    def _build_index_name(self, index_name: str | None) -> str: ...
    def validate(self) -> None: ...
    def create_record_type(self) -> None: ...
    def create_metadata_model(self) -> None: ...
    def create_record_class(self) -> None: ...
    def create_resource_class(self) -> None: ...
    def create_service_class(self) -> None: ...
