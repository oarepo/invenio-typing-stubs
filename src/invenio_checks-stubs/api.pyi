# Written by rpte-stubs. Put changes into stubs.toml, not here. ac58a96ace6df778
from datetime import datetime
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.records.api import Draft, Record
from invenio_records_resources.services.uow import UnitOfWork

from .models import CheckConfig, CheckRun, CheckRunStatus

class ChecksAPI:
    @classmethod
    def get_runs(
        cls, record: Draft | Record, is_draft: bool | None = None, community_id: str | None = None
    ) -> list[CheckRun]: ...
    @classmethod
    def get_configs(cls, community_ids: list[str] | set[str], target_type: str | None = None) -> list[CheckConfig]: ...
    @classmethod
    def _create_or_update_check_run(
        cls,
        config: CheckConfig,
        record: Draft | Record,
        previous_run: CheckRun | None,
        is_draft: bool,
        status: CheckRunStatus,
        state: dict[str, Any],
        result: dict[str, Any] | None = None,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
    ) -> CheckRun: ...
    @classmethod
    def get_target(cls, check_run: CheckRun) -> Draft | Record: ...
    @classmethod
    def run_check(
        cls,
        config: CheckConfig,
        record: Draft | Record,
        uow: UnitOfWork,
        is_draft: bool | None = None,
        sync: bool = False,
        started: datetime | None = None,
        **kwargs: Any,
    ) -> CheckRun: ...
    @classmethod
    def extract_run_errors(cls, runs: list[CheckRun]) -> list[dict[str, Any]]: ...
    @classmethod
    def rerun_check(cls, check_run_id: str, identity: Identity) -> CheckRun: ...
