# Written by rpte-stubs. Put changes into stubs.toml, not here. cd0df0302d8d1450
from invenio_records_resources.services.records.components.base import ServiceComponent

from .access import AccessComponent
from .custom_fields import CustomFieldsComponent
from .files import RDMDraftFilesComponent as RDMDraftFilesComponent
from .internal_notes import InternalNotesComponent as InternalNotesComponent
from .metadata import MetadataComponent
from .pids import ParentPIDsComponent, PIDsComponent
from .record_deletion import RecordDeletionComponent
from .record_files import RecordFilesProcessorComponent as RecordFilesProcessorComponent
from .review import ReviewComponent
from .verified import ContentModerationComponent

DefaultRecordsComponents: list[type[ServiceComponent]]

__all__ = (
    "AccessComponent",
    "ContentModerationComponent",
    "CustomFieldsComponent",
    "MetadataComponent",
    "PIDsComponent",
    "ParentPIDsComponent",
    "RecordDeletionComponent",
    "ReviewComponent",
    "DefaultRecordsComponents",
)
