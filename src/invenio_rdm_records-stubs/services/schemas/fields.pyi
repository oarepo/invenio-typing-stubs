# Written by rpte-stubs. Put changes into stubs.toml, not here. e01bbadc3287acbc
from marshmallow_utils.fields import SanitizedHTML as SanitizedHTMLBase

class SanitizedHTML(SanitizedHTMLBase):
    _tags: list[str] | None
    _attrs: dict[str, list[str]] | None

    @property
    def tags(self) -> list[str]: ...
    @tags.setter
    def tags(self, value: list[str] | None) -> None: ...
    @property
    def attrs(self) -> dict[str, list[str]]: ...
    @attrs.setter
    def attrs(self, value: dict[str, list[str]] | None) -> None: ...
