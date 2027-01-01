# Written by rpte-stubs. Put changes into stubs.toml, not here. 8b2bc56bb86704df
from collections.abc import Callable, Mapping
from datetime import datetime
from typing import Any

from invenio_jobs.models import Job, Run
from jinja2.sandbox import SandboxedEnvironment

jinja_env: SandboxedEnvironment

def eval_tpl_str(val: Any, ctx: Mapping[str, Any]) -> Any: ...
def walk_values(obj: Any, transform_fn: Callable[[Any], Any]) -> Any | None: ...
def job_arg_json_dumper(obj: datetime) -> str: ...
def send_run_notification(run: Run, job: Job) -> None: ...
