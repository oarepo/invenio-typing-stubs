# Written by rpte-stubs. Put changes into stubs.toml, not here. 7ae9646c0728f73a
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

class DomainAdminMixin:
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

class DomainsListView(DomainAdminMixin, AdminResourceListView):
    name: str
    title: LazyString
    menu_label: LazyString
    category: LazyString
    icon: str
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]
    search_config_name: str
    search_sort_config_name: str
    search_facets_config_name: str
    template: str
    search_request_headers: Mapping[str, str]

class FormMixin:
    form_fields: dict[str, dict[str, Any]]

class DomainsCreateView(DomainAdminMixin, FormMixin, AdminResourceCreateView):
    name: str
    url: str
    title: LazyString

class DomainsEditView(DomainAdminMixin, FormMixin, AdminResourceEditView):
    name: str
    url: str
    title: LazyString

class DomainsDetailView(DomainAdminMixin, AdminResourceDetailView):
    url: str
    name: str
    title: LazyString
    item_field_list: Mapping[str, Mapping[str, bool | LazyString | int]]
