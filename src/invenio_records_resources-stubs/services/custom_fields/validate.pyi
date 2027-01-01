# Written by rpte-stubs. Put changes into stubs.toml, not here. 01782b3622a9822c
from invenio_records_resources.services.custom_fields.base import BaseCF

from .errors import (
    CustomFieldsNotConfigured as CustomFieldsNotConfigured,
    InvalidCustomFieldsNamespace as InvalidCustomFieldsNamespace,
)

def validate_custom_fields(
    available_fields: list[BaseCF],
    namespaces: set[str] | None = None,
    given_fields: list[str] | tuple[str, ...] | None = None,
) -> None: ...
