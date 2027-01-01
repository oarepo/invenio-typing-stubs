# Written by rpte-stubs. Put changes into stubs.toml, not here. ff62910298a947ac
from collections.abc import Mapping
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_administration.views.base import (
    AdminResourceDetailView as AdminResourceDetailView,
    AdminResourceEditView as AdminResourceEditView,
    AdminResourceListView as AdminResourceListView,
)
from invenio_i18n import lazy_gettext as _

class PageListView(AdminResourceListView):
    api_endpoint: str
    name: str
    resource_config: str
    search_request_headers: Mapping[str, str]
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
    search_config_name: str
    search_facets_config_name: str
    search_sort_config_name: str

class PageEditView(AdminResourceEditView):
    name: str
    url: str
    resource_config: str
    pid_path: str
    api_endpoint: str
    title: LazyString
    list_view_name: str
    form_fields: Mapping[str, Mapping[str, Any]]

class PageDetailView(AdminResourceDetailView):
    url: str
    api_endpoint: str
    name: str
    resource_config: str
    title: LazyString
    display_edit: bool
    display_delete: bool
    list_view_name: str
    pid_path: str
    item_field_list: Mapping[str, Mapping[str, bool | LazyString | int]]
