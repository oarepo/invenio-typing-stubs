# Written by rpte-stubs. Put changes into stubs.toml, not here. 732dfe8c29a7b08d
from invenio_drafts_resources.services.records.schema import VersionsSchema as VersionsSchemaBase
from marshmallow_utils.permissions import FieldPermissionsMixin

class VersionsSchema(VersionsSchemaBase, FieldPermissionsMixin):
    field_dump_permissions: dict[str, str]
