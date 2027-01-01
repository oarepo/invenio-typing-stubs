# Written by rpte-stubs. Put changes into stubs.toml, not here. c8e2b795ea19f6a3
from collections.abc import Callable

from flask.app import Flask
from invenio_accounts.proxies import current_db_change_history as current_db_change_history
from invenio_accounts.signals import (
    datastore_post_commit as datastore_post_commit,
    datastore_pre_commit as datastore_pre_commit,
)
from invenio_base.utils import entry_points as entry_points
from invenio_db import db as db

from . import config as config
from .records.hooks import post_commit as post_commit, pre_commit as pre_commit
from .resources import (
    DomainsResource as DomainsResource,
    DomainsResourceConfig as DomainsResourceConfig,
    GroupsResource as GroupsResource,
    GroupsResourceConfig as GroupsResourceConfig,
    UsersResource as UsersResource,
    UsersResourceConfig as UsersResourceConfig,
)
from .services import (
    DomainsService as DomainsService,
    DomainsServiceConfig as DomainsServiceConfig,
    GroupsService as GroupsService,
    GroupsServiceConfig as GroupsServiceConfig,
    UsersService as UsersService,
    UsersServiceConfig as UsersServiceConfig,
)

class InvenioUsersResources(object):
    users_service: UsersService
    groups_service: GroupsService
    domains_service: DomainsService
    users_resource: UsersResource
    groups_resource: GroupsResource
    domains_resource: DomainsResource
    actions_registry: dict[str, list[Callable[..., None]]]

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def init_services(self, app: Flask) -> None: ...
    def init_resources(self, app: Flask) -> None: ...
    def init_db_hooks(self) -> None: ...
    def init_actions_registry(self) -> None: ...
    def _register_entry_point(self, registry: dict[str, list[Callable[..., None]]], ep_name: str) -> None: ...

def finalize_app(app: Flask) -> None: ...
def api_finalize_app(app: Flask) -> None: ...
def init(app: Flask) -> None: ...
