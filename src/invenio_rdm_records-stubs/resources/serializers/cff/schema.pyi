# Written by rpte-stubs. Put changes into stubs.toml, not here. 47757e5f95761c37
from typing import Any

from flask_resources.serializers import BaseSerializerSchema as BaseSerializerSchema
from invenio_i18n import lazy_gettext as _
from marshmallow.fields import Constant, Method
from marshmallow.utils import _Missing
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

from ....services.schemas.fields import SanitizedHTML as SanitizedHTML

type _JSON = dict[str, Any]

def _serialize_person(person: dict[str, Any]) -> dict[str, str]: ...
def _serialize_org(org: dict[str, dict[str, str]]) -> dict[str, str]: ...

class CFFSchema(BaseSerializerSchema):
    allowed_types: set[str]
    type: Method
    abstract: SanitizedHTML
    authors: Method
    cff_version: Constant
    contact: Method
    date_released: Method
    doi: Method
    identifiers: Method
    keywords: Method
    license: Method
    license_url: Method
    message: Method
    repository_code: Method
    title: _SanitizedUnicode
    version: SanitizedHTML

    def get_authors(self, obj: _JSON) -> list[dict[str, str]]: ...
    def get_contact(self, obj: _JSON) -> _Missing: ...
    def get_date_released(self, obj: _JSON) -> str: ...
    def get_doi(self, obj: _JSON) -> _Missing: ...
    def get_identifiers(self, obj: _JSON) -> list[dict[str, str]]: ...
    def get_keywords(self, obj: _JSON) -> list[str]: ...
    def get_license(self, obj: _JSON) -> list[str]: ...
    def get_license_url(self, obj: _JSON) -> _Missing: ...
    def get_repository_code(self, obj: _JSON) -> _Missing: ...
    def get_type(self, obj: _JSON) -> _Missing: ...
    def get_message(self, obj: _JSON) -> str: ...
