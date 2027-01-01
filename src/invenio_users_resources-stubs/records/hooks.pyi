# Written by rpte-stubs. Put changes into stubs.toml, not here. 6ffe84d55b018717
from invenio_accounts.models import Domain as Domain, Role as Role, User as User
from invenio_accounts.proxies import current_db_change_history as current_db_change_history
from sqlalchemy.orm.scoping import scoped_session

from ..services.domains.tasks import delete_domains as delete_domains, reindex_domains as reindex_domains
from ..services.groups.tasks import reindex_groups as reindex_groups, unindex_groups as unindex_groups
from ..services.users.tasks import reindex_users as reindex_users, unindex_users as unindex_users

def _role_user_ids(role: Role) -> list[int]: ...
def pre_commit(sender: None, session: scoped_session) -> None: ...
def post_commit(sender: None, session: scoped_session) -> None: ...
