# Written by rpte-stubs. Put changes into stubs.toml, not here. e873c5d1d1408ecd
from typing import Any

from invenio_access.permissions import Identity as Identity, system_identity as system_identity
from invenio_communities.communities.records.api import Community
from invenio_communities.proxies import current_communities as current_communities
from invenio_db.uow import UnitOfWork
from invenio_i18n import lazy_gettext as _
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_search.engine import dsl as dsl
from invenio_vocabularies.proxies import current_service as vocab_service

from .tasks import delete_community as delete_community, restore_community as restore_community

def _get_communities_for_user(user_id: str) -> list[Community]: ...
def on_block(user_id: int, uow: UnitOfWork | None = None, **kwargs: Any) -> None: ...
def on_restore(user_id: int, uow: UnitOfWork | None = None, **kwargs: Any) -> None: ...
def on_approve(user_id: int, uow: UnitOfWork | None = None, **kwargs: Any) -> None: ...
