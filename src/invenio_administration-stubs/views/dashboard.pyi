# Written by rpte-stubs. Put changes into stubs.toml, not here. d50ba82c4e5621ea
from collections.abc import Sequence

from flask_babel.speaklater import LazyString
from flask_principal import IdentityContext
from invenio_access.permissions import Permission
from invenio_administration.permissions import (
    administration_dashboard_permission as administration_dashboard_permission,
)
from invenio_administration.views.base import AdminView as AdminView
from invenio_i18n import lazy_gettext as _

class AdminDashboardView(AdminView):
    template: str
    name: str
    url: str
    icon: str
    title: LazyString
    menu_label: LazyString
    decorators: Sequence[IdentityContext]

    def get_permission(self) -> Permission: ...
