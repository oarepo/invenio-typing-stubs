# Written by rpte-stubs. Put changes into stubs.toml, not here. c32ebfa993234ee8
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

class OaiPmhListView(AdminResourceListView):
    api_endpoint: str
    api_endpoint_name: str
    name: str
    resource_config: str
    search_request_headers: Mapping[str, str]
    title: LazyString
    category: LazyString
    pid_path: str
    icon: str
    template: str
    display_search: bool
    display_delete: bool
    display_edit: bool
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]
    search_config_name: str
    search_facets_config_name: str
    search_sort_config_name: str
    create_view_name: str
    resource_name: str

class OaiPmhEditView(AdminResourceEditView):
    name: str
    url: str
    resource_config: str
    pid_path: str
    api_endpoint: str
    api_endpoint_name: str
    title: LazyString
    list_view_name: LazyString
    form_fields: Mapping[str, Mapping[str, Any]]

class OaiPmhCreateView(AdminResourceCreateView):
    name: str
    url: str
    resource_config: str
    pid_path: str
    api_endpoint: str
    api_endpoint_name: str
    title: LazyString
    list_view_name: LazyString
    form_fields: Mapping[str, Mapping[str, Any]]

class OaiPmhDetailView(AdminResourceDetailView):
    url: str
    api_endpoint: str
    api_endpoint_name: str
    search_request_headers: dict[str, str]
    name: str
    resource_config: str
    title: LazyString
    template: str
    display_delete: bool
    display_edit: bool
    list_view_name: LazyString
    pid_path: str
    item_field_list: Mapping[str, Mapping[str, bool | LazyString | int]]
