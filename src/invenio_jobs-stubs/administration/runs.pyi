# Written by rpte-stubs. Put changes into stubs.toml, not here. 1e18bcc1223d6580
from collections.abc import Callable, Mapping
from typing import Any

from invenio_administration.views.base import AdminResourceListView
from invenio_jobs.administration.jobs import JobsAdminMixin

class RunsDetailsView(JobsAdminMixin, AdminResourceListView):
    url: str
    search_request_headers: Mapping[str, str]
    request_headers: Mapping[str, str]
    name: str
    resource_config: str
    title: str
    disabled: Callable[[], bool]
    template: str
    list_view_name: str
    pid_value: str

    def get_context(self, **kwargs: Any) -> dict[str, Any]: ...
    def _get_logs(
        self, pid_value: str
    ) -> tuple[list[dict[str, Any]], list[int | str] | None, list[dict[str, str | int]]]: ...
    def _get_run_dict(self, job_id: str, pid_value: str) -> dict[str, Any]: ...
    def _format_datetime(self, timestamp: str) -> str: ...
