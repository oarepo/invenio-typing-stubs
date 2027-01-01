# Written by rpte-stubs. Put changes into stubs.toml, not here. 1847512b40e63f5b
from collections.abc import Sequence

from flask_babel.speaklater import LazyString
from flask_principal import IdentityContext
from invenio_access.permissions import Permission
from invenio_administration.views.base import AdminView

class AdminDashboardView(AdminView):
    template: str
    name: str
    url: str
    icon: str
    title: LazyString
    menu_label: LazyString
    decorators: Sequence[IdentityContext]

    def get_permission(self) -> Permission: ...
