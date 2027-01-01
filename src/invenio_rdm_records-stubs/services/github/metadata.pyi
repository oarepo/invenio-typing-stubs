# Written by rpte-stubs. Put changes into stubs.toml, not here. 770340d386f3843c
from _typeshed import Incomplete
from invenio_i18n import _ as _
from invenio_rdm_records.services.github.release import RDMGithubRelease

class RDMReleaseMetadata(object):
    rdm_release: RDMGithubRelease

    def __init__(self, rdm_github_release: RDMGithubRelease) -> None: ...
    @property
    def related_identifiers(self) -> dict[str, dict[str, str] | str]: ...
    @property
    def title(self) -> str: ...
    @property
    def description(self) -> str: ...
    @property
    def default_metadata(
        self,
    ) -> dict[
        str,
        str
        | dict[str, str]
        | list[dict[str, str | dict[str, str]]]
        | list[dict[str, dict[str, str] | list[dict[str, str]]]]
        | Incomplete,
    ]: ...
    @property
    def repo_license(self) -> str | None: ...
    @property
    def contributors(self) -> list[dict[str, dict[str, str] | list[dict[str, str]]]]: ...
    @property
    def citation_metadata(self) -> dict[str, Incomplete]: ...
    @property
    def extra_metadata(self) -> dict[str, Incomplete]: ...
    def load_extra_metadata(self) -> dict[str, Incomplete]: ...
    def load_citation_file(
        self, citation_file_name: str | None
    ) -> Incomplete | None | dict[Incomplete, Incomplete]: ...
    def load_citation_metadata(
        self, citation_data: Incomplete | None | dict[Incomplete, Incomplete]
    ) -> dict[str, Incomplete]: ...
