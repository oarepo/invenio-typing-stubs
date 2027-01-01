# Written by rpte-stubs. Put changes into stubs.toml, not here. c9e3023a67a372b0
from invenio_records_resources.services.custom_fields.base import BaseCF

def validate_custom_fields(
    available_fields: list[BaseCF],
    namespaces: set[str] | None = None,
    given_fields: list[str] | tuple[str, ...] | None = None,
) -> None: ...
