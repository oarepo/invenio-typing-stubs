# Written by rpte-stubs. Put changes into stubs.toml, not here. 6f0cbc27027feb8c
from collections.abc import Callable

from invenio_users_resources.ext import InvenioUsersResources
from invenio_users_resources.services.domains.service import DomainsService
from invenio_users_resources.services.groups.service import GroupsService
from invenio_users_resources.services.users.service import UsersService

current_user_resources: InvenioUsersResources
current_users_service: UsersService
current_groups_service: GroupsService
current_domains_service: DomainsService
current_actions_registry: dict[str, list[Callable[..., None]]]
