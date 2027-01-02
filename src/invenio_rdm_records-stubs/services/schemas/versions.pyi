# Written by rpte-stubs. Put changes into stubs.toml, not here. 314d31787b4c4fe1
from collections.abc import Mapping

from invenio_drafts_resources.services.records.schema import VersionsSchema as VersionsSchemaBase
from marshmallow_utils.permissions import FieldPermissionsMixin as FieldPermissionsMixin

class VersionsSchema(VersionsSchemaBase, FieldPermissionsMixin):
    field_dump_permissions: Mapping[str, str]
