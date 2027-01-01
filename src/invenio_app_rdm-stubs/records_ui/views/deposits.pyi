# Written by rpte-stubs. Put changes into stubs.toml, not here. d4d36aee2c65167a
from typing import Any

from flask.wrappers import Response
from flask_babel.speaklater import LazyString
from flask_login import login_required
from invenio_communities.communities.resources.serializer import UICommunityJSONSerializer as UICommunityJSONSerializer
from invenio_communities.communities.services.results import CommunityItem
from invenio_communities.errors import CommunityDeletedError as CommunityDeletedError
from invenio_communities.proxies import current_communities as current_communities
from invenio_communities.views.communities import render_community_theme_template as render_community_theme_template
from invenio_i18n import lazy_gettext as _
from invenio_i18n.ext import current_i18n as current_i18n
from invenio_rdm_records.proxies import current_rdm_records as current_rdm_records
from invenio_rdm_records.records.api import RDMDraft, RDMRecord, get_files_quota as get_files_quota
from invenio_rdm_records.resources.serializers import UIJSONSerializer as UIJSONSerializer
from invenio_rdm_records.services.schemas import RDMRecordSchema as RDMRecordSchema
from invenio_rdm_records.services.schemas.utils import dump_empty as dump_empty
from invenio_rdm_records.views import file_transfer_type as file_transfer_type
from invenio_records_resources.proxies import current_transfer_registry as current_transfer_registry
from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError
from invenio_records_resources.services.files.results import FileList
from invenio_records_resources.services.records.results import RecordItem
from invenio_search.engine import dsl as dsl
from invenio_vocabularies.proxies import current_service as vocabulary_service
from invenio_vocabularies.records.models import VocabularyScheme as VocabularyScheme
from opensearch_dsl.query import Term

from ..utils import (
    evaluate_file_modification as evaluate_file_modification,
    evaluate_quota_increase as evaluate_quota_increase,
    evaluate_record_deletion as evaluate_record_deletion,
    set_default_value as set_default_value,
)
from .decorators import (
    no_cache_response as no_cache_response,
    pass_draft as pass_draft,
    pass_draft_community as pass_draft_community,
    pass_draft_files as pass_draft_files,
    secret_link_or_login_required as secret_link_or_login_required,
)
from .filters import get_scheme_label as get_scheme_label

type _JSON = dict[str, Any]

def get_form_pids_config(
    record: RDMDraft | None = None,
) -> list[
    dict[
        str,
        str
        | bool
        | LazyString
        | list[dict[str, list[str] | str | LazyString]]
        | dict[str, list[str] | str | LazyString]
        | None,
    ]
]: ...
def get_record_permissions(actions: list[str], record: RDMRecord | RDMDraft | None = None) -> dict[str, bool]: ...

class VocabulariesOptions:
    _vocabularies: dict[
        str,
        list[dict[str, str]]
        | dict[str, list[dict[str, str]]]
        | dict[str, list[dict[str, LazyString | str]]]
        | dict[str, list[dict[str, str]] | list[dict[str, LazyString | str]]],
    ]

    def __init__(self) -> None: ...
    def _get_label(self, hit: dict[str, Any]) -> str: ...
    def _get_type_subtype_label(self, hit: dict[str, Any], type_labels: dict[str, str]) -> tuple[str, str]: ...
    def _resource_types(self, extra_filter: Term) -> list[dict[str, str]]: ...
    def _dump_vocabulary_w_basic_fields(
        self, vocabulary_type: str, extra_filter: Term | None = None
    ) -> list[dict[str, str]]: ...
    def depositable_resource_types(self) -> list[dict[str, str]]: ...
    def subjects(self) -> dict[str, list[dict[str, LazyString | str]]]: ...
    def title_types(self) -> dict[str, list[dict[str, str]]]: ...
    def creator_roles(self) -> dict[str, list[dict[str, str]]]: ...
    def contributor_roles(self) -> dict[str, list[dict[str, str]]]: ...
    def description_types(self) -> dict[str, list[dict[str, str]]]: ...
    def date_types(self) -> dict[str, list[dict[str, str]]]: ...
    def relation_types(self) -> list[dict[str, str]]: ...
    def linkable_resource_types(self) -> list[dict[str, str]]: ...
    def _dump_identifier_schemes(self, config_key: str) -> list[dict[str, LazyString | str]]: ...
    def _dump_identifiers(self, vocab_key: str, config_key: str) -> None: ...
    def identifiers(self) -> None: ...
    def related_identifiers(self) -> None: ...
    def deletion_request_removal_reasons(self) -> list[dict[str, str]]: ...
    def dump(self) -> dict[str, Any]: ...

def load_custom_fields() -> dict[str, Any]: ...
def get_user_communities_memberships() -> dict[str, str]: ...
def get_form_config(**kwargs: Any) -> dict[str, Any]: ...
def get_actual_files_quota(draft: RDMDraft | None) -> dict[str, int]: ...
def get_search_url() -> str: ...
def new_record() -> dict[str, Any]: ...
@login_required
def deposit_create(community: CommunityItem | None = None, community_ui: _JSON | None = None) -> str: ...
def deposit_edit(
    pid_value: str, draft: RecordItem | None = None, draft_files: FileList | None = None, files_locked: bool = True
) -> str: ...
def community_upload(pid_value: str) -> Response: ...
