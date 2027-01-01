# Written by rpte-stubs. Put changes into stubs.toml, not here. c3586605bc35a712
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Bool, MatchAll, MatchNone

def permission_filter(permission: BasePermissionPolicy | None) -> Bool | MatchAll | MatchNone: ...
