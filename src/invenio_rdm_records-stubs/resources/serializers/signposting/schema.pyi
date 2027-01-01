# Written by rpte-stubs. Put changes into stubs.toml, not here. 52171931b7c0dbc2
from typing import Any

import idutils as idutils
from invenio_base import invenio_url_for as invenio_url_for
from marshmallow import Schema, post_dump
from marshmallow.fields import Method
from marshmallow.utils import _Missing

from ..utils import get_vocabulary_props as get_vocabulary_props

type _JSON = dict[str, Any]

class LandingPageSchema(Schema):
    author: Method
    cite_as: Method
    describedby: Method
    item: Method
    license: Method
    type: Method

    def serialize_author(self, obj: _JSON, **kwargs: Any) -> list[dict[str, str]]: ...
    def serialize_cite_as(self, obj: _JSON, **kwargs: Any) -> _Missing: ...
    def serialize_describedby(self, obj: _JSON, **kwargs: Any) -> list[dict[str, str]]: ...
    def serialize_item(self, obj: _JSON, **kwargs: Any) -> _Missing: ...
    def _serialize_typed_link(self, href: str, mimetype: str) -> dict[str, str]: ...
    def serialize_license(self, obj: _JSON, **kwargs: Any) -> list[dict[str, str]]: ...
    def serialize_type(self, obj: _JSON, **kwargs: Any) -> list[dict[str, str]]: ...

class LandingPageLvl1Schema(LandingPageSchema):
    linkset: Method

    def serialize_linkset(self, obj: _JSON, **kwargs: Any) -> list[dict[str, str]]: ...
    @post_dump
    def fallback_to_lvl2_linkset_only_if_collections_too_big(
        self, data: dict[str, list[dict[str, str]]], **kwargs: Any
    ) -> dict[str, list[dict[str, str]]]: ...

class LandingPageLvl2Schema(LandingPageSchema):
    anchor: Method

    def serialize_anchor(self, obj: _JSON, **kwargs: Any) -> str: ...

class ContentResourceSchema(Schema):
    anchor: Method
    collection: Method
    record_dict: dict[str, Any]

    def __init__(self, record_dict: dict[str, Any], **kwargs: Any) -> None: ...
    def serialize_anchor(self, obj: _JSON, **kwargs: Any) -> str: ...
    def serialize_collection(self, obj: _JSON, **kwargs: Any) -> list[dict[str, str]]: ...

class MetadataResourceSchema(Schema):
    anchor: Method
    describes: Method

    def serialize_anchor(self, obj: _JSON, **kwargs: Any) -> str: ...
    def serialize_describes(self, obj: _JSON, **kwargs: Any) -> list[dict[str, str]]: ...

class FAIRSignpostingProfileLvl2Schema(Schema):
    linkset: Method

    def serialize_linkset(self, obj: _JSON, **kwargs: Any) -> list[dict[str, Any]]: ...
