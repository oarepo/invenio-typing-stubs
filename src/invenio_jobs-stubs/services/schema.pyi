# Written by rpte-stubs. Put changes into stubs.toml, not here. 7a0b0b5dc7e53167
from builtins import type as _type
from inspect import Parameter
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_jobs.api import AttrDict
from invenio_users_resources.records.api import UserAggregate
from invenio_users_resources.services import schemas as user_schemas
from invenio_users_resources.services.schemas import SystemUserSchema, UserSchema as _UserSchema
from marshmallow import Schema, post_load, pre_dump, pre_load
from marshmallow.fields import (
    UUID,
    Boolean,
    Constant,
    DateTime,
    Dict,
    Enum,
    Field,
    Integer,
    List,
    Method,
    Nested,
    Raw,
    String,
)
from marshmallow.schema import Schema as _Schema
from marshmallow.validate import Length
from marshmallow_oneofschema import OneOfSchema
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode, TZDateTime as TZDateTime
from marshmallow_utils.permissions import FieldPermissionsMixin as FieldPermissionsMixin
from marshmallow_utils.validators import LazyOneOf as LazyOneOf
from opensearch_dsl.response.hit import Hit

from ..models import RunStatusEnum as RunStatusEnum, Task as Task
from ..proxies import current_jobs as current_jobs

def _not_blank(**kwargs: Any) -> Length: ...

class TaskParameterSchema(Schema):
    name: SanitizedUnicode
    default: Method
    kind: String

    def dump_default(self, obj: Parameter) -> bool | int | float | str | None: ...

class TaskSchema(Schema, FieldPermissionsMixin):
    name: SanitizedUnicode
    description: SanitizedUnicode
    parameters: Dict

class IntervalScheduleSchema(Schema):
    type: Constant
    days: Integer
    seconds: Integer
    microseconds: Integer
    milliseconds: Integer
    minutes: Integer
    hours: Integer
    weeks: Integer

class CrontabScheduleSchema(Schema):
    type: Constant
    minute: String
    hour: String
    day_of_week: String
    day_of_month: String
    month_of_year: String

class CustomArgsSchema(Schema):
    args: Raw

class ScheduleSchema(OneOfSchema):
    def get_obj_type(self, obj: dict[str, int | str]) -> str: ...

    type_schemas: dict[str, _type[CrontabScheduleSchema | IntervalScheduleSchema]]
    type_field_remove: bool

class JobArgumentsSchema(OneOfSchema):
    type_field_remove: bool
    type_field: str
    type_schemas: dict[str, _type[_Schema]]

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def get_obj_type(self, obj: dict[str, dict[str, list[dict[str, Any]]]]) -> str: ...
    def get_data_type(self, data: dict[str, dict[str, Any]]) -> str: ...

class JobSchema(Schema, FieldPermissionsMixin):
    class Meta:
        unknown: str

    id: UUID
    created: TZDateTime
    updated: TZDateTime
    title: SanitizedUnicode
    description: SanitizedUnicode
    active: Boolean
    task: String
    default_queue: String
    default_args: Raw
    run_args: Dict
    args: Field
    schedule: Nested
    notification_emails: List
    notification_statuses: List
    last_run: Nested
    last_runs: Raw

    @post_load
    def nest_notifications(
        self, data: dict[str, bool | str | None], many: bool = False, **kwargs: Any
    ) -> dict[str, bool | str | None]: ...
    @pre_dump
    def unflatten_notifications(self, obj: AttrDict, many: bool = False, **kwargs: Any) -> AttrDict: ...
    @pre_dump
    def dump_last_runs(self, obj: AttrDict, many: bool = False, **kwargs: Any) -> AttrDict: ...
    @pre_dump
    def dump_run_args(self, obj: AttrDict, many: bool = False, **kwargs: Any) -> AttrDict: ...
    @pre_load
    def args_adapter(self, obj: dict[str, bool | str], many: bool, **kwargs: Any) -> dict[str, bool | str]: ...

class JobEditSchema(JobSchema):
    task: String
    args: Nested
    custom_args: Raw

class UserSchema(OneOfSchema):
    def get_obj_type(self, obj: UserAggregate) -> str: ...

    type_schemas: dict[str, _type[SystemUserSchema | _UserSchema]]

class RunSchema(Schema, FieldPermissionsMixin):
    class Meta:
        unknown: str

    id: UUID
    job_id: UUID
    created: TZDateTime
    updated: TZDateTime
    started_by_id: Integer
    started_by: Nested
    started_at: TZDateTime
    finished_at: TZDateTime
    status: Enum
    message: SanitizedUnicode
    task_id: UUID
    parent_run_id: UUID
    subtasks: List
    total_subtasks: Integer
    completed_subtasks: Integer
    failed_subtasks: Integer
    errored_entries: Integer
    total_entries: Integer
    title: SanitizedUnicode
    args: Nested
    custom_args: Raw
    queue: String

    @post_load
    def load_custom_args(self, obj: dict[str, Any], many: bool, **kwargs: Any) -> dict[str, Any]: ...

class LogContextSchema(Schema):
    job_id: String
    run_id: String
    identity_id: String
    task_id: String
    parent_task_id: String

class JobLogEntrySchema(Schema):
    timestamp: DateTime
    level: String
    message: String
    module: String
    function: String
    line: Integer
    context: dict[str, str | None]
    sort: List

    def dump(self, obj: AttrDict | Hit, **kwargs: Any) -> dict[str, Any]: ...
