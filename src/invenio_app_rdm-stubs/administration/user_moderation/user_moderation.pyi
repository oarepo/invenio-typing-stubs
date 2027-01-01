# Written by rpte-stubs. Put changes into stubs.toml, not here. c35fec89cf9f3d1a
from collections.abc import Mapping
from functools import partial
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_administration.views.base import AdminResourceDetailView, AdminResourceListView
from invenio_requests.customizations.user_moderation import UserModerationRequest
from invenio_requests.services.schemas import RequestSchema

class UserModerationListView(AdminResourceListView):
    api_endpoint: str
    extension_name: str
    name: str
    resource_config: str
    request_headers: Mapping[str, str]
    title: LazyString
    menu_label: LazyString
    category: LazyString
    pid_path: str
    icon: str
    template: str
    order: int
    display_search: bool
    display_delete: bool
    display_create: bool
    display_edit: bool
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]
    actions: dict[str, Mapping[str, Any]]
    search_config_name: str
    search_facets_config_name: str
    search_sort_config_name: str

    @property
    def request_type(self) -> UserModerationRequest: ...
    @classmethod
    def get_service_schema(cls) -> RequestSchema: ...
    @staticmethod
    def disabled() -> bool: ...
    def init_search_config(self) -> partial[dict[str, Any]]: ...

class UserModerationRequestDetailView(AdminResourceDetailView):
    url: str
    extension_name: str
    api_endpoint: str
    name: str
    resource_config: str
    title: LazyString
    display_delete: bool
    display_edit: bool
    list_view_name: str
    pid_path: str
    request_headers: Mapping[str, str]
    template: str

    @classmethod
    def get_service_schema(cls) -> RequestSchema: ...

    item_field_list: Mapping[str, Mapping[str, bool | LazyString | int]]
