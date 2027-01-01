# Written by rpte-stubs. Put changes into stubs.toml, not here. 31a9f2716e121afd
from _typeshed import Incomplete
from flask_admin.contrib.sqla import ModelView
from invenio_i18n import gettext as _

from .models import OAISet as OAISet

class OAISetModelView(ModelView):
    filter_converter: Incomplete
    can_create: bool
    can_edit: bool
    can_delete: bool
    can_view_details: bool
    column_list: tuple[str, str, str, str, str]
    column_details_list: tuple[str, str, str, str, str, str, str]
    column_filters: tuple[str, str, str]
    column_default_sort: tuple[str, bool]
    column_searchable_list: list[str]
    page_size: int

    def edit_form(self, obj: OAISet) -> Incomplete: ...

set_adminview: dict[str, str | type[OAISetModelView | OAISet]]
