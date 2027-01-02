# Written by rpte-stubs. Put changes into stubs.toml, not here. 543af94e272326ad
from typing import Any

from invenio_i18n import get_locale as get_locale
from marshmallow import fields, pre_load
from marshmallow.fields import Dict, List
from marshmallow_utils.fields import URL as URL, IdentifierSet as IdentifierSet, SanitizedUnicode as SanitizedUnicode
from marshmallow_utils.schemas import IdentifierSchema as IdentifierSchema

from ...services.schema import (
    BaseVocabularySchema as BaseVocabularySchema,
    ContribVocabularyRelationSchema as ContribVocabularyRelationSchema,
    i18n_strings as i18n_strings,
)
from .config import subject_schemes as subject_schemes

class StringOrListOfStrings(fields.Raw):
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> str: ...

class SubjectSchema(BaseVocabularySchema):
    id: SanitizedUnicode
    scheme: SanitizedUnicode
    subject: SanitizedUnicode
    title: Dict
    props: Dict
    identifiers: IdentifierSet
    synonyms: List

    @pre_load
    def add_subject_from_title(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...

class SubjectRelationSchema(ContribVocabularyRelationSchema):
    class Meta:
        unknown: str

    ftf_name: str
    parent_field_name: str
    subject: SanitizedUnicode
    scheme: SanitizedUnicode
    title: Dict
    props: Dict
    identifiers: IdentifierSet
    synonyms: List
