# Written by rpte-stubs. Put changes into stubs.toml, not here. b05c6a473ca9568d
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

class BannerListView(AdminResourceListView):
    api_endpoint: str
    name: str
    resource_config: str
    title: LazyString
    menu_label: LazyString
    category: LazyString
    pid_path: str
    icon: str
    display_search: bool
    display_delete: bool
    display_create: bool
    display_edit: bool
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]
    create_view_name: str
    search_config_name: str
    search_sort_config_name: str

common_form_fields: dict[str, dict[str, Any]]

class BannerEditView(AdminResourceEditView):
    name: str
    url: str
    resource_config: str
    pid_path: str
    api_endpoint: str
    title: LazyString
    list_view_name: str
    form_fields: Mapping[str, Mapping[str, Any]]

class BannerCreateView(AdminResourceCreateView):
    name: str
    url: str
    resource_config: str
    pid_path: str
    api_endpoint: str
    title: LazyString
    list_view_name: str
    form_fields: Mapping[str, Mapping[str, Any]]

class BannerDetailView(AdminResourceDetailView):
    url: str
    api_endpoint: str
    name: str
    resource_config: str
    title: LazyString
    display_delete: bool
    display_edit: bool
    list_view_name: str
    pid_path: str
    item_field_list: Mapping[str, Mapping[str, bool | LazyString | int]]
