# Written by rpte-stubs. Put changes into stubs.toml, not here. 3bf266754a8354c4
from collections.abc import Mapping
from functools import partial
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_administration.views.base import (
    AdminResourceCreateView as AdminResourceCreateView,
    AdminResourceDetailView as AdminResourceDetailView,
    AdminResourceListView as AdminResourceListView,
)
from invenio_i18n import lazy_gettext as _
from invenio_search_ui.searchconfig import search_app_config as search_app_config

from .permissions import can_access_user_administration as can_access_user_administration

USERS_ITEM_LIST: dict[str, dict[str, LazyString | int | str]]
USERS_ITEM_DETAIL: dict[str, dict[str, LazyString | int]]
USERS_DEFAULT_FORM_ITEMS: dict[str, dict[str, LazyString | int]]

class UserAdminAccessMixin:
    def dispatch_request(self, *args: Any, **kwargs: Any) -> str: ...

class UsersListView(UserAdminAccessMixin, AdminResourceListView):
    api_endpoint: str
    extension_name: str
    name: str
    resource_config: str
    title: LazyString
    menu_label: LazyString
    category: LazyString
    pid_path: str
    icon: str
    display_search: bool
    display_delete: bool
    display_edit: bool
    display_create: bool
    create_view_name: str
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]
    search_config_name: str
    search_sort_config_name: str
    search_facets_config_name: str
    template: str
    actions: dict[str, Mapping[str, Any]]

    def init_search_config(self) -> partial[dict[str, Any]]: ...

class UsersDetailView(UserAdminAccessMixin, AdminResourceDetailView):
    url: str
    api_endpoint: str
    search_request_headers: dict[str, str]
    extension_name: str
    name: str
    resource_config: str
    title: LazyString
    display_delete: bool
    display_edit: bool
    pid_path: str
    list_view_name: str
    item_field_list: Mapping[str, Mapping[str, bool | LazyString | int]]

class UsersCreateView(AdminResourceCreateView):
    url: str
    api_endpoint: str
    extension_name: str
    name: str
    resource_config: str
    title: LazyString
    pid_path: str
    list_view_name: str
    form_fields: Mapping[str, Mapping[str, Any]]
