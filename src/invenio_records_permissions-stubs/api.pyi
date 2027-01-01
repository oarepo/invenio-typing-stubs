# Written by rpte-stubs. Put changes into stubs.toml, not here. dfa08526e12386ca
from invenio_records_permissions.policies.base import BasePermissionPolicy
from opensearch_dsl.query import Bool, MatchAll, MatchNone

def permission_filter(permission: BasePermissionPolicy | None) -> Bool | MatchAll | MatchNone: ...
