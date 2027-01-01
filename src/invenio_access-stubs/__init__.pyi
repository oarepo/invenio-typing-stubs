# Written by rpte-stubs. Put changes into stubs.toml, not here. 627b7731cec41a46
from flask_principal import ActionNeed

from .ext import InvenioAccess
from .factory import action_factory
from .models import ActionRoles, ActionSystemRoles, ActionUsers
from .permissions import (
    ParameterizedActionNeed,
    Permission,
    SystemRoleNeed,
    any_user,
    authenticated_user,
    superuser_access,
)
from .proxies import current_access

__version__: str

__all__ = (
    "ActionNeed",
    "ActionRoles",
    "ActionSystemRoles",
    "ActionUsers",
    "InvenioAccess",
    "ParameterizedActionNeed",
    "Permission",
    "SystemRoleNeed",
    "__version__",
    "action_factory",
    "any_user",
    "authenticated_user",
    "current_access",
    "superuser_access",
)
