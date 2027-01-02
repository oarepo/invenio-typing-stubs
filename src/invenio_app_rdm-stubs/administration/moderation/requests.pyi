# Written by rpte-stubs. Put changes into stubs.toml, not here. 180bbe6300602e67
from collections.abc import Mapping
from functools import partial
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_administration.views.base import (
    AdminResourceDetailView as AdminResourceDetailView,
    AdminResourceListView as AdminResourceListView,
)
from invenio_i18n import lazy_gettext as _
from invenio_i18n.ext import current_i18n as current_i18n
from invenio_rdm_records.requests.record_deletion import RecordDeletion
from invenio_requests.proxies import current_requests as current_requests
from invenio_requests.services.schemas import RequestSchema
from invenio_search_ui.searchconfig import search_app_config as search_app_config
from invenio_users_resources.proxies import current_user_resources as current_user_resources
from invenio_vocabularies.proxies import current_service as vocabulary_service
from marshmallow.schema import Schema
from marshmallow_utils.fields.babel import gettext_from_dict as gettext_from_dict

class ModerationRequestListView(AdminResourceListView):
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
    display_read: bool
    search_config_name: str
    search_facets_config_name: str
    search_sort_config_name: str
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]

    @property
    def request_type(self) -> RecordDeletion: ...
    @classmethod
    def get_service_schema(cls) -> RequestSchema: ...
    @staticmethod
    def disabled() -> bool: ...
    def init_search_config(self) -> partial[dict[str, Any]]: ...

class ModerationRequestDetailView(AdminResourceDetailView):
    url: str
    extension_name: str
    api_endpoint: str
    name: str
    resource_config: str
    title: LazyString
    display_delete: bool
    display_edit: bool
    pid_path: str
    template: str

    @classmethod
    def get_service_schema(cls) -> Schema: ...
    def get_context(
        self, pid_value: str | None = None
    ) -> dict[
        str,
        bool
        | str
        | None
        | list[str]
        | LazyString
        | dict[str, Any]
        | dict[str, dict[str, Any]]
        | Mapping[str, str]
        | Mapping[str, Mapping[str, bool | LazyString | int]],
    ]: ...
