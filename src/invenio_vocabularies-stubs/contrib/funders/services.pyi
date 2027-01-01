# Written by rpte-stubs. Put changes into stubs.toml, not here. 5bd921b31766a79a
from invenio_records_resources.services.records.config import RecordServiceConfig
from invenio_records_resources.services.records.service import RecordService

from .funders import record_type as record_type

FundersServiceConfig: type[RecordServiceConfig]
FundersService: type[RecordService]
