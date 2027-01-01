# Written by rpte-stubs. Put changes into stubs.toml, not here. 36c5dc23b55adabe
from typing import Any

from marshmallow import Schema, validates_schema
from marshmallow.fields import Boolean, Field

class EntityReferenceBaseSchema(Schema):
    @validates_schema
    def there_can_be_only_one(self, data: dict[str, bool | str], **kwargs: Any) -> None: ...
    @classmethod
    def create_from_dict(
        cls, allowed_types: list[str], special_fields: dict[str, Boolean] | None = None
    ) -> type[EntityReferenceBaseSchema]: ...

class MultipleEntityReferenceBaseSchema(EntityReferenceBaseSchema):
    @classmethod
    def create_from_dict(
        cls, allowed_types: list[str], special_fields: dict[str, Field] | None = None
    ) -> type[MultipleEntityReferenceBaseSchema]: ...
