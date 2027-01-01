# Written by rpte-stubs. Put changes into stubs.toml, not here. cee34275fa025842
from typing import TYPE_CHECKING

from _typeshed import Incomplete
from flask_babel.speaklater import LazyString

if TYPE_CHECKING:
    from invenio_rdm_records.services.vcs.release import RDMVCSRelease

class RDMReleaseMetadata(object):
    rdm_release: RDMVCSRelease

    def __init__(self, rdm_vcs_release: RDMVCSRelease) -> None: ...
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
        | LazyString
        | dict[str, str]
        | list[dict[str, dict[str, str] | str]]
        | list[dict[str, dict[str, str] | list[dict[str, str]]]],
    ]: ...
    @property
    def contributors(self) -> list[dict[str, dict[str, str] | list[dict[str, str]]]]: ...
    @property
    def citation_metadata(self) -> dict[str, Incomplete] | None: ...
    @property
    def extra_metadata(self) -> dict[str, Incomplete]: ...
    def load_extra_metadata(self) -> dict[str, Incomplete]: ...
    def load_citation_file(self, citation_file_name: str | None) -> dict[str, Incomplete] | None: ...
    def load_citation_metadata(self, citation_data: dict[str, Incomplete] | None) -> dict[str, Incomplete] | None: ...
