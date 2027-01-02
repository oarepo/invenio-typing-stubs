# Written by rpte-stubs. Put changes into stubs.toml, not here. 20afae6f5a5db122
from typing import Any

from flask_resources.serializers import BaseSerializerSchema as BaseSerializerSchema
from idutils import is_ror as is_ror
from invenio_access.permissions import system_identity as system_identity
from invenio_base import invenio_url_for as invenio_url_for
from invenio_i18n import get_locale as get_locale, lazy_gettext as _
from invenio_records.dictutils import dict_lookup as dict_lookup
from marshmallow import Schema, post_dump
from marshmallow.fields import Constant, List, Method, String
from marshmallow.utils import _Missing
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode
from marshmallow_utils.fields.babel import gettext_from_dict as gettext_from_dict
from marshmallow_utils.html import strip_html as strip_html

from ....proxies import current_rdm_records_service as current_rdm_records_service
from ...serializers.ui.schema import current_default_locale as current_default_locale
from ..utils import get_preferred_identifier as get_preferred_identifier, get_vocabulary_props as get_vocabulary_props

type _JSON = dict[str, Any]

RELATED_IDENTIFIER_SCHEMES: set[str]

def get_scheme_datacite(scheme: str, config_name: str, default: str | None = None) -> str: ...

class PersonOrOrgSchema4(Schema):
    name: String
    nameType: Method
    givenName: String
    familyName: String
    nameIdentifiers: Method
    affiliation: Method

    def get_name_type(self, obj: dict[str, Any]) -> str: ...
    def get_name_identifiers(self, obj: dict[str, Any]) -> list[dict[str, str]]: ...
    def get_affiliation(self, obj: dict[str, Any]) -> list[dict[str, str]] | _Missing: ...
    @post_dump(pass_many=False)
    def capitalize_name_type(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...

class CreatorSchema4(PersonOrOrgSchema4): ...

class ContributorSchema4(PersonOrOrgSchema4):
    contributorType: Method

    def get_role(self, obj: dict[str, dict[str, Any]]) -> str: ...

class SubjectSchema4(Schema):
    subject: String
    valueURI: String
    subjectScheme: String

class DataCite43Schema(BaseSerializerSchema):
    types: Method
    titles: Method
    creators: List
    contributors: List
    publisher: String
    publicationYear: Method
    subjects: Method
    dates: Method
    language: Method
    identifiers: Method
    relatedIdentifiers: Method
    sizes: List
    formats: List
    version: SanitizedUnicode
    rightsList: Method
    descriptions: Method
    geoLocations: Method
    fundingReferences: Method
    schemaVersion: Constant
    is_parent: bool

    def __init__(self, is_parent: bool = False, **kwargs: Any) -> None: ...
    def get_type(self, obj: _JSON) -> dict[str, str] | _Missing: ...
    def _merge_main_and_additional(
        self, obj: _JSON, field: str, default_type: str | None = None
    ) -> list[dict[str, str]] | _Missing: ...
    def get_titles(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
    def get_descriptions(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
    def get_publication_year(self, obj: _JSON) -> _Missing | str: ...
    def get_dates(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
    def get_language(self, obj: _JSON) -> _Missing | str: ...
    def get_identifiers(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
    def get_related_identifiers(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
    def get_locations(self, obj: _JSON) -> list[dict[str, Any]] | _Missing: ...
    def get_subjects(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
    def get_rights(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
    def get_funding(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...

class DataCite45Schema(BaseSerializerSchema):
    doi: String
    types: Method
    titles: Method
    creators: List
    contributors: List
    publisher: Method
    publicationYear: Method
    subjects: Method
    dates: Method
    language: Method
    alternateIdentifiers: Method
    relatedIdentifiers: Method
    sizes: List
    formats: List
    version: SanitizedUnicode
    rightsList: Method
    descriptions: Method
    geoLocations: Method
    fundingReferences: Method
    schemaVersion: Constant
    is_parent: bool

    def __init__(self, is_parent: bool = False, **kwargs: Any) -> None: ...
    def get_type(self, obj: _JSON) -> dict[str, str]: ...
    def _merge_main_and_additional(
        self, obj: _JSON, field: str, default_type: str | None = None
    ) -> list[dict[str, str]]: ...
    def get_titles(self, obj: _JSON) -> list[dict[str, str]]: ...
    def get_descriptions(self, obj: _JSON) -> list[dict[str, str]]: ...
    def get_publisher(self, obj: _JSON) -> dict[str, str] | _Missing: ...
    def get_publication_year(self, obj: _JSON) -> str: ...
    def get_dates(self, obj: _JSON) -> list[dict[str, str]]: ...
    def get_language(self, obj: _JSON) -> _Missing | str: ...
    def get_alternate_identifiers(self, obj: _JSON) -> list[dict[str, str]]: ...
    def get_related_identifiers(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
    def get_locations(self, obj: _JSON) -> list[dict[str, Any]] | _Missing: ...
    def get_subjects(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
    def get_rights(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
    def get_funding(self, obj: _JSON) -> list[dict[str, str]] | _Missing: ...
