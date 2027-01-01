# Written by rpte-stubs. Put changes into stubs.toml, not here. 41fcfcd2ffcb864a
from _typeshed import Incomplete
from flask_babel import LazyString
from flask_principal import Identity
from invenio_accounts.models import User
from invenio_github.api import GitHubRelease
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.services.results import RDMDraftItem, RDMRecordItem
from invenio_records_resources.services.uow import UnitOfWork

from .metadata import RDMReleaseMetadata

def _get_user_identity(user: User) -> Identity: ...

class RDMGithubRelease(GitHubRelease):
    metadata_cls: type[RDMReleaseMetadata]

    @property
    def metadata(
        self,
    ) -> dict[
        str,
        str
        | LazyString
        | dict[str, str]
        | list[dict[str, str | dict[str, str]]]
        | list[dict[str, dict[str, str] | list[dict[str, str]]]]
        | list[dict[str, str]]
        | list[dict[str, dict[str, str | LazyString]]]
        | Incomplete,
    ]: ...
    def get_custom_fields(self) -> dict[str, str]: ...
    def get_owner(self) -> dict[str, dict[str, str] | list[dict[str, str]]] | None: ...
    def resolve_record(self) -> RDMRecordItem | None: ...
    def _resolve_record_obj(self) -> RDMRecord: ...
    def _upload_files_to_draft(self, identity: Identity, draft: RDMDraftItem, uow: UnitOfWork) -> None: ...
    def publish(self) -> RDMRecordItem: ...
    def process_release(self) -> RDMRecordItem: ...
    def serialize_record(self) -> str: ...
    @property
    def record_url(self) -> str: ...
    @property
    def badge_title(self) -> str | None: ...
    @property
    def badge_value(self) -> str: ...
