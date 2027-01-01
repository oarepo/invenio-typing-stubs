# Written by rpte-stubs. Put changes into stubs.toml, not here. 00c8f3555a1ce104
from typing import Any, Self, overload

from invenio_rdm_records.records.api import RDMParent
from invenio_records.systemfields import SystemField as SystemField

from ..access_settings import AccessSettings as AccessSettings
from ..grants import Grants as Grants
from ..links import Links as Links
from ..owners import Owner as Owner

class ParentRecordAccess:
    grant_cls: type[Grants]
    links_cls: type[Links]
    owner_cls: type[Owner]
    settings_cls: type[AccessSettings]
    _owned_by: Owner
    grants: Grants
    links: Links
    _settings: AccessSettings
    errors: list[Exception]

    def __init__(
        self,
        owned_by: Owner | None = None,
        grants: Grants | None = None,
        links: Links | None = None,
        owner_cls: type[Owner] | None = None,
        settings: AccessSettings | None = None,
        grants_cls: type[Grants] | None = None,
        links_cls: type[Links] | None = None,
        settings_cls: type[AccessSettings] | None = None,
    ) -> None: ...
    @property
    def owned_by(self) -> Owner: ...
    @owned_by.setter
    def owned_by(self, value: dict[str, int | str] | None) -> None: ...
    @property
    def owner(self) -> Owner: ...
    @owner.setter
    def owner(self, value: dict[str, int | str]) -> None: ...
    @property
    def settings(self) -> AccessSettings: ...
    @settings.setter
    def settings(self, value: dict[str, bool | int | str | None]) -> None: ...
    def dump(self) -> dict[str, Any]: ...
    def refresh_from_dict(self, access_dict: dict[str, Any]) -> None: ...
    @classmethod
    def from_dict(
        cls,
        access_dict: dict[str, Any],
        owner_cls: type[Owner] | None = None,
        grants_cls: type[Grants] | None = None,
        links_cls: type[Links] | None = None,
        settings_cls: type[AccessSettings] | None = None,
    ) -> ParentRecordAccess: ...
    def __repr__(self) -> str: ...

class ParentRecordAccessField(SystemField):
    _access_obj_class: type[ParentRecordAccess]

    def __init__(self, key: str = "access", access_obj_class: type[ParentRecordAccess] = ...) -> None: ...
    def obj(self, instance: RDMParent) -> ParentRecordAccess: ...
    def set_obj(self, record: RDMParent, obj: dict[str, Any] | ParentRecordAccess) -> None: ...
    @overload
    def __get__(self, record: None, owner: type[RDMParent] | None = ...) -> Self: ...
    @overload
    def __get__(self, record: RDMParent, owner: type[RDMParent] | None = ...) -> ParentRecordAccess: ...
    def __set__(self, record: RDMParent, obj: dict[str, Any] | ParentRecordAccess) -> None: ...
    def pre_commit(self, record: Any) -> None: ...
