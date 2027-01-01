# Written by rpte-stubs. Put changes into stubs.toml, not here. bcadd0d3817aa55c
from collections import namedtuple
from functools import partial
from typing import Any

from flask_principal import ActionNeed as ActionNeed, Identity as Identity, Need as Need, Permission as _Permission

from .models import (
    ActionRoles as ActionRoles,
    ActionSystemRoles as ActionSystemRoles,
    ActionUsers as ActionUsers,
    get_action_cache_key as get_action_cache_key,
)
from .proxies import current_access as current_access

_Need = namedtuple("Need", ["method", "value", "argument"])

ParameterizedActionNeed: partial[_Need]
SystemRoleNeed: partial[Need]
superuser_access: Need
any_user: Need
authenticated_user: Need
system_process: Need
system_user_id: str
system_identity: Identity

class _P(namedtuple("Permission", ["needs", "excludes"])):
    def update(self, permission: _P) -> None: ...

class Permission(_Permission):
    allow_by_default: bool
    _permissions: _P | None
    explicit_needs: set[Need | tuple]
    explicit_excludes: set[Need]

    def __init__(self, *needs: Any) -> None: ...
    @staticmethod
    def _cache_key(action_need: Need) -> str: ...
    @staticmethod
    def _split_actionsneeds(needs: set[Need | tuple]) -> tuple[set[Need], set[Need | tuple]]: ...
    def _load_permissions(self) -> None: ...
    def _expand_action(self, explicit_action: Need) -> _P: ...
    @property
    def needs(self) -> set[Need]: ...
    @property
    def excludes(self) -> set[Need]: ...
    def allows(self, identity: Identity) -> bool: ...

system_permission: Permission
