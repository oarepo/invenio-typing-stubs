# Written by rpte-stubs. Put changes into stubs.toml, not here. 4a41b9d5edfe1b3a
from invenio_drafts_resources.services.records.service import RecordService
from invenio_records_resources.services.base.config import _make_cls as _make_cls
from invenio_records_resources.services.records.components.files import FilesAttrConfig as FilesAttrConfig

from .base import BaseRecordFilesComponent as BaseRecordFilesComponent

class DraftFilesComponent(BaseRecordFilesComponent):
    service: RecordService
