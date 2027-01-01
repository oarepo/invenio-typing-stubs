# Written by rpte-stubs. Put changes into stubs.toml, not here. c0b665835173a439
from typing import Any

from flask_principal import Identity
from invenio_files_rest.errors import InvalidKeyError as InvalidKeyError
from invenio_files_rest.models import Bucket
from invenio_i18n import gettext as _
from invenio_records_resources.records.api import Record
from invenio_records_resources.records.systemfields.files.manager import FilesManager
from invenio_records_resources.services.base.config import _make_cls as _make_cls
from invenio_records_resources.services.records.service import RecordService

from .base import ServiceComponent as ServiceComponent

type _JSON = dict[str, Any]

class FileConfigMixin:
    _files_attr_key: str | None
    _files_data_key: str | None
    _files_bucket_attr_key: str | None
    _files_bucket_id_attr_key: str | None

    @property
    def files_attr_key(self) -> str: ...
    @property
    def files_data_key(self) -> str: ...
    @property
    def files_bucket_attr_key(self) -> str: ...
    @property
    def files_bucket_id_attr_key(self) -> str: ...
    def get_record_files(self, record: Record) -> FilesManager: ...
    def get_record_bucket(self, record: Record) -> Bucket | None: ...
    def get_record_bucket_id(self, record: Record) -> Bucket | None: ...

class BaseRecordFilesComponent(FileConfigMixin, ServiceComponent):
    service: RecordService

    def __init__(self, service: RecordService) -> None: ...
    def _validate_files_enabled(self, record: Record, enabled: bool) -> None: ...
    def assign_files_enabled(self, record: Record, enabled: bool) -> None: ...
    def assign_files_default_preview(self, record: Record, default_preview: str | None) -> None: ...
    def create(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: Record | None = None,
        errors: list[dict[str, Any]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...

FilesAttrConfig: dict[str, str]

class FilesComponent(BaseRecordFilesComponent):
    service: RecordService
