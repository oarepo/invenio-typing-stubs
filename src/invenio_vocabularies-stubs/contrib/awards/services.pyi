# Written by rpte-stubs. Put changes into stubs.toml, not here. 57bb0dd441c10cee
from invenio_records_resources.services.records.config import RecordServiceConfig
from invenio_records_resources.services.records.service import RecordService

from .awards import record_type as record_type

AwardsServiceConfig: type[RecordServiceConfig]
AwardsService: type[RecordService]
