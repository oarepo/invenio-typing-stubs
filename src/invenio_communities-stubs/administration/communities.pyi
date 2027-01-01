# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ca355fe69e900b2
from collections.abc import Mapping
from functools import partial
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_administration.views.base import (
    AdminResourceDetailView as AdminResourceDetailView,
    AdminResourceListView as AdminResourceListView,
)
from invenio_communities.communities.schema import CommunityFeaturedSchema as CommunityFeaturedSchema
from invenio_i18n import lazy_gettext as _
from invenio_search_ui.searchconfig import search_app_config as search_app_config

class CommunityListView(AdminResourceListView):
    api_endpoint: str
    name: str
    resource_config: str
    search_request_headers: Mapping[str, str]
    title: LazyString
    menu_label: LazyString
    category: LazyString
    pid_path: str
    icon: str
    template: str
    display_search: bool
    display_delete: bool
    display_create: bool
    display_edit: bool
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]
    actions: dict[str, Mapping[str, Any]]
    search_config_name: str
    search_facets_config_name: str
    search_sort_config_name: str

    def init_search_config(self) -> partial[dict[str, Any]]: ...

class CommunityDetailView(AdminResourceDetailView):
    url: str
    api_endpoint: str
    name: str
    resource_config: str
    title: LazyString
    template: str
    display_delete: bool
    display_edit: bool
    list_view_name: str
    pid_path: str
    request_headers: Mapping[str, str]
    actions: dict[str, Mapping[str, Any]]
    item_field_list: Mapping[str, Mapping[str, bool | LazyString | int]]
