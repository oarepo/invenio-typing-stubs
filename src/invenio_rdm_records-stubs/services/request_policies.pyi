# Written by rpte-stubs. Put changes into stubs.toml, not here. ab3d59dea05c5c31
from dataclasses import dataclass
from datetime import timedelta
from typing import Any, Optional

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_access.permissions import authenticated_user as authenticated_user, system_permission as system_permission
from invenio_administration.permissions import administration_permission as administration_permission
from invenio_drafts_resources.records.api import Draft, Record
from invenio_i18n import lazy_gettext as _
from invenio_rdm_records.proxies import current_rdm_records_storage_service as current_rdm_records_storage_service
from invenio_rdm_records.records.api import RDMDraft, RDMRecord

type _JSON = dict[str, Any]

class BasePolicy:
    id: str
    description: str
    tombstone_description: str

    def is_allowed(self, identity: Identity, record: Any | None = None) -> bool: ...
    def evaluate(self, identity: Identity, record: Any | None) -> bool: ...
    @property
    def to_dict(self) -> _JSON: ...

class GracePeriodPolicy(BasePolicy):
    id: str
    grace_period: timedelta
    description: str
    tombstone_description: str

    def __init__(self, grace_period: timedelta = ...) -> None: ...
    def is_allowed(self, identity: Identity, record: RDMRecord | None = None) -> bool: ...
    def evaluate(self, identity: Identity, record: RDMRecord) -> bool: ...

class RequestDeletionPolicy(BasePolicy):
    id: str
    grace_period: timedelta
    description: str

    def __init__(self, grace_period: timedelta = ...) -> None: ...
    def is_allowed(self, identity: Identity, record: RDMRecord | None = None) -> bool: ...
    def evaluate(self, identity: Identity, record: RDMRecord) -> bool: ...

class FileModificationGracePeriodPolicy(BasePolicy):
    id: str
    grace_period: timedelta
    description: str

    def __init__(self, grace_period: timedelta = ...) -> None: ...
    def is_allowed(self, identity: Identity, record: RDMRecord | None = None) -> bool: ...
    def evaluate(self, identity: Identity, record: RDMRecord) -> bool: ...

class FileModificationAdminPolicy(BasePolicy):
    id: str
    description: LazyString

    def is_allowed(self, identity: Identity, record: RDMRecord | None = None) -> bool: ...
    def evaluate(self, identity: Identity, record: RDMRecord) -> bool: ...

class QuotaIncreasePolicy(BasePolicy):
    id: str
    description: LazyString

    def is_allowed(self, identity: Identity, record: RDMDraft | None = None) -> bool: ...
    def evaluate(self, identity: Identity, record: RDMDraft) -> bool: ...

class QuotaIncreaseAdminPolicy(BasePolicy):
    id: str
    description: LazyString

    def is_allowed(self, identity: Identity, record: RDMRecord | RDMDraft | None = None) -> bool: ...
    def evaluate(self, identity: Identity, record: RDMRecord | RDMDraft | None) -> bool: ...

class PolicyEvaluator:
    @dataclass
    class Result:
        enabled: bool
        valid_user: bool = ...
        allowed: bool = ...
        policy: Optional[BasePolicy] = ...

    @classmethod
    def evaluate_allowed(cls, enabled: str, policy_config: str, identity: Identity) -> PolicyEvaluator.Result: ...
    @classmethod
    def evaluate_policies(
        cls, enabled: str, policy_config: str, identity: Identity, record: Draft | Record | None
    ) -> PolicyEvaluator.Result: ...
    @classmethod
    def evaluate_identity(cls, identity: Identity) -> PolicyEvaluator.Result: ...
    @classmethod
    def evaluate(cls, identity: Identity, record: Any | None) -> dict[str, PolicyEvaluator.Result]: ...

class RDMRecordDeletionPolicy(PolicyEvaluator):
    @classmethod
    def evaluate(cls, identity: Identity, record: Draft | Record) -> dict[str, PolicyEvaluator.Result]: ...
    @classmethod
    def get_policy_description(cls, policy_id: str | None) -> str | None: ...

class FileModificationPolicyEvaluator(PolicyEvaluator):
    @classmethod
    def evaluate(cls, identity: Identity, record: RDMRecord) -> dict[str, PolicyEvaluator.Result]: ...

class QuotaIncreasePolicyEvaluator(PolicyEvaluator):
    @classmethod
    def evaluate_identity(cls, identity: Identity) -> PolicyEvaluator.Result: ...
    @classmethod
    def evaluate(cls, identity: Identity, record: RDMDraft | None) -> dict[str, PolicyEvaluator.Result]: ...
