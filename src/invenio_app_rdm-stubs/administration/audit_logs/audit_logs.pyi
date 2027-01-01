# Written by rpte-stubs. Put changes into stubs.toml, not here. a7f3a742f810e629
from collections.abc import Mapping
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_administration.views.base import AdminResourceListView as AdminResourceListView
from invenio_i18n import lazy_gettext as _

class AuditLogListView(AdminResourceListView):
    api_endpoint: str
    extension_name: str
    name: str
    resource_config: str
    title: LazyString
    menu_label: LazyString
    category: LazyString
    pid_path: str
    icon: str
    template: str
    order: int
    search_request_headers: Mapping[str, str]
    display_search: bool
    display_delete: bool
    display_create: bool
    display_edit: bool
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]
    actions: dict[str, Mapping[str, Any]]
    search_config_name: str
    search_facets_config_name: str
    search_sort_config_name: str

    @staticmethod
    def disabled() -> bool: ...
