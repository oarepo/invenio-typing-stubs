# Written by rpte-stubs. Put changes into stubs.toml, not here. 813e6d5d9bcbf390
from collections.abc import Callable, Mapping
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_administration.views.base import (
    AdminResourceCreateView as AdminResourceCreateView,
    AdminResourceEditView as AdminResourceEditView,
    AdminResourceListView as AdminResourceListView,
)
from invenio_i18n import lazy_gettext as _
from invenio_jobs.config import JOBS_QUEUES as JOBS_QUEUES
from invenio_jobs.models import RunStatusEnum as RunStatusEnum, Task as Task
from invenio_jobs.services.schema import JobEditSchema as JobEditSchema, JobSchema as JobSchema, RunSchema as RunSchema
from invenio_jobs.services.ui_schema import ScheduleUISchema as ScheduleUISchema

class JobsAdminMixin:
    api_endpoint: str
    resource_config: str
    pid_path: str
    display_search: bool
    display_delete: bool
    display_create: bool
    display_edit: bool
    search_config_name: str
    search_sort_config_name: str
    search_facets_config_name: str
    actions: dict[str, dict[str, LazyString | int | str | type[RunSchema | ScheduleUISchema]]]

class JobsListView(JobsAdminMixin, AdminResourceListView):
    name: str
    search_request_headers: Mapping[str, str]
    title: str
    menu_label: str
    category: str
    icon: str
    template: str
    create_view_name: str
    display_delete: bool
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]

class JobsDetailsView(JobsAdminMixin, AdminResourceListView):
    url: str
    search_request_headers: Mapping[str, str]
    request_headers: Mapping[str, str]
    name: str
    resource_config: str
    title: str
    disabled: Callable[[], bool]
    display_delete: bool
    template: str
    list_view_name: str
    pid_value: str
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]

    def get_api_endpoint(self, pid_value: str | None = None) -> str: ...
    def get_details_api_endpoint(self) -> str: ...
    def get_context(self, **kwargs: Any) -> dict[str, Any]: ...

class JobsFormMixin:
    @property
    def form_fields(
        self,
    ) -> dict[str, dict[str, LazyString | str | bool | list[dict[str, str | LazyString | None]] | int]]: ...

class JobsEditView(JobsAdminMixin, JobsFormMixin, AdminResourceEditView):
    name: str
    url: str
    title: str
    list_view_name: str

    def get(self, pid_value: str | None = None) -> str: ...
    @property
    def form_fields(
        self,
    ) -> dict[str, dict[str, LazyString | int | str | bool | list[dict[str, LazyString | str | None]]]]: ...

class JobsCreateView(JobsAdminMixin, JobsFormMixin, AdminResourceCreateView):
    name: str
    url: str
    api_endpoint: str
    title: str
    list_view_name: str
