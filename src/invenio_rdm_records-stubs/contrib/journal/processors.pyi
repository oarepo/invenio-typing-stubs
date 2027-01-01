# Written by rpte-stubs. Put changes into stubs.toml, not here. 965569bb5701d591
from typing import Any

from flask_resources.serializers import DumperMixin as DumperMixin

class JournalDataciteDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...

class JournalDublinCoreDumper(DumperMixin):
    def post_dump(
        self, data: dict[str, list[str]], original: Any | None = None, **kwargs: Any
    ) -> dict[str, list[str]]: ...

class JournalMarcXMLDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...

class JournalCSLDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...

class JournalSchemaorgDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...
