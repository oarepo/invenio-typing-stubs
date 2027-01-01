# Written by rpte-stubs. Put changes into stubs.toml, not here. 9cb5409708cf1d0b
from invenio_drafts_resources.services.records.service import RecordService

from .base import BaseRecordFilesComponent

class DraftFilesComponent(BaseRecordFilesComponent):
    service: RecordService
