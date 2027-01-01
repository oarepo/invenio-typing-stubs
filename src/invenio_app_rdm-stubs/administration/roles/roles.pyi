# Written by rpte-stubs. Put changes into stubs.toml, not here. 4765503f0fe6fbe3
from collections.abc import Mapping
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_administration.views.base import (
    AdminResourceCreateView as AdminResourceCreateView,
    AdminResourceDetailView as AdminResourceDetailView,
    AdminResourceEditView as AdminResourceEditView,
    AdminResourceListView as AdminResourceListView,
)
from invenio_i18n import lazy_gettext as _

from ..users.permissions import can_access_user_administration as can_access_user_administration

class RoleAdminMixin:
    resource_config: str
    extension_name: str
    api_endpoint: str
    pid_path: str
    create_view_name: str
    list_view_name: str
    display_search: bool
    display_delete: bool
    display_create: bool
    display_edit: bool
    search_config_name: str
    search_sort_config_name: str
    search_facets_config_name: str

    @staticmethod
    def disabled() -> bool: ...
    def dispatch_request(self, **kwargs: Any) -> str: ...

class RolesListView(RoleAdminMixin, AdminResourceListView):
    name: str
    title: LazyString
    menu_label: LazyString
    category: LazyString
    icon: str
    order: int
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]
    search_request_headers: Mapping[str, str]

class RolesDetailView(RoleAdminMixin, AdminResourceDetailView):
    url: str
    name: str
    title: LazyString
    item_field_list: Mapping[str, Mapping[str, bool | LazyString | int]]

class RolesCreateView(RoleAdminMixin, AdminResourceCreateView):
    name: str
    url: str
    title: LazyString
    form_fields: Mapping[str, Mapping[str, Any]]

class RolesEditView(RoleAdminMixin, AdminResourceEditView):
    name: str
    url: str
    title: LazyString
    form_fields: Mapping[str, Mapping[str, Any]]
