# Written by rpte-stubs. Put changes into stubs.toml, not here. 714eb4e7542b3139
from collections.abc import Mapping

from flask_principal import Identity
from invenio_checks.api import ChecksAPI as ChecksAPI
from invenio_checks.models import CheckRun as CheckRun
from invenio_db.uow import ModelDeleteOp as ModelDeleteOp, UnitOfWork
from invenio_rdm_records.requests.community_inclusion import SubmitAction
from invenio_rdm_records.requests.community_submission import CancelAction
from invenio_requests.customizations.actions import CancelAction as _CancelAction, CreateAction, RequestAction

from ..requests import community_inclusion as community_inclusion, community_submission as community_submission

BaseCommunitySubmissionCreateAction: type[CreateAction]
BaseCommunitySubmissionCancelAction: type[CancelAction]

class SubmissionCreateAction(BaseCommunitySubmissionCreateAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class SubmissionCancelAction(BaseCommunitySubmissionCancelAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class CommunitySubmission(community_submission.CommunitySubmission):
    available_actions: Mapping[str, type[RequestAction]]

BaseCommunityInclussionSubmitAction: type[SubmitAction]
BaseCommunityInclusionCancelAction: type[_CancelAction]

class InclusionSubmitAction(community_inclusion.SubmitAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class InclusionCancelAction(BaseCommunityInclusionCancelAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class CommunityInclusion(community_inclusion.CommunityInclusion):
    available_actions: Mapping[str, type[RequestAction]]
