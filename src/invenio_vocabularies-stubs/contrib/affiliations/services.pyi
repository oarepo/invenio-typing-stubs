# Written by rpte-stubs. Put changes into stubs.toml, not here. c1c93acb36ea6126
from invenio_records_resources.services.records.config import RecordServiceConfig
from invenio_records_resources.services.records.service import RecordService

from .affiliations import record_type as record_type

AffiliationsServiceConfig: type[RecordServiceConfig]
AffiliationsService: type[RecordService]
