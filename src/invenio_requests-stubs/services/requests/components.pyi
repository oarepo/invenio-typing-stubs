# Written by rpte-stubs. Put changes into stubs.toml, not here. 47e4c829db584e33
from typing import Any

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_i18n import _ as _
from invenio_records_resources.services.errors import ValidationErrorGroup as ValidationErrorGroup
from invenio_records_resources.services.records.components import (
    DataComponent as DataComponent,
    ServiceComponent as ServiceComponent,
)
from invenio_requests.customizations.event_types import (
    LogEventType as LogEventType,
    ReviewersUpdatedType as ReviewersUpdatedType,
)
from invenio_requests.proxies import (
    current_events_service as current_events_service,
    current_request_files_service as current_request_files_service,
)
from invenio_requests.records.api import Request, RequestEvent, RequestFile as RequestFile
from invenio_requests.services.events.service import RequestEventsService
from invenio_requests.services.requests.results import RequestItem
from invenio_requests.services.requests.service import RequestsService

type _JSON = dict[str, Any]

class RequestNumberComponent(ServiceComponent):
    service: RequestsService  # type: ignore

    def create(
        self, identity: Identity, data: _JSON | None = None, record: Request | None = None, **kwargs: Any
    ) -> None: ...

class EntityReferencesComponent(ServiceComponent):
    service: RequestsService  # type: ignore

    def create(
        self, identity: Identity, data: _JSON | None = None, record: Request | None = None, **kwargs: Any
    ) -> None: ...

class RequestDataComponent(DataComponent):
    service: RequestsService  # type: ignore

    def update(
        self, identity: Identity, data: _JSON | None = None, record: Request | None = None, **kwargs: Any
    ) -> None: ...

class RequestReviewersComponent(ServiceComponent):
    service: RequestsService  # type: ignore

    def _reviewers_updated(
        self, previous_reviewers: list[dict[str, str]], new_reviewers: list[dict[str, str]]
    ) -> tuple[str, list[dict[str, str]]]: ...
    def _validate_reviewers(self, reviewers: list[dict[str, str]]) -> None: ...
    def _ensure_no_duplicates(self, reviewers: list[dict[str, str]]) -> list[dict[str, str]]: ...
    def update(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: Request | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...

class RequestPayloadComponent(DataComponent):
    service: RequestsService  # type: ignore

    def update(
        self, identity: Identity, data: _JSON | None = None, record: Request | None = None, **kwargs: Any
    ) -> None: ...

class RequestLockComponent(ServiceComponent):
    service: RequestsService  # type: ignore

    def lock_request(
        self, identity: Identity, record: RequestItem | None = None, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> None: ...
    def unlock_request(
        self, identity: Identity, record: RequestItem | None = None, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> None: ...

class RequestCommentFileValidationComponent(ServiceComponent):
    service: RequestEventsService  # type: ignore

    def _check_file_references(
        self,
        identity: Identity,
        data: _JSON | None = None,
        event: RequestEvent | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def create(
        self,
        identity: Identity,
        data: _JSON | None = None,
        event: RequestEvent | None = None,
        errors: list[dict[str, Any]] | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def update_comment(
        self,
        identity: Identity,
        data: _JSON | None = None,
        event: RequestEvent | None = None,
        request: Request | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...

class RequestCommentFileCleanupComponent(ServiceComponent):
    service: RequestEventsService  # type: ignore

    def update_comment(
        self,
        identity: Identity,
        data: _JSON | None = None,
        event: RequestEvent | None = None,
        request: Request | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def delete_comment(
        self,
        identity: Identity,
        data: _JSON | None = None,
        event: RequestEvent | None = None,
        request: Request | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
