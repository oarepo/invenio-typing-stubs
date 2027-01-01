# Written by rpte-stubs. Put changes into stubs.toml, not here. 7e1a05a34566fb5f
from invenio_access.models import ActionRoles as ActionRoles
from invenio_accounts.models import Role as Role, userrole as userrole
from invenio_communities.members import MemberModel as MemberModel
from invenio_db import db as db

def execute_upgrade() -> None: ...
