# Written by rpte-stubs. Put changes into stubs.toml, not here. b5284f69e28a0f61
from invenio_records.models import RecordMetadataBase

from .funders import record_type as record_type

FundersMetadata: type[RecordMetadataBase]
