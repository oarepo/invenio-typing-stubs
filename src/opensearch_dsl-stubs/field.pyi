# Written by rpte-stubs. Put changes into stubs.toml, not here. ae8aff7c0b732b35
from collections.abc import Mapping
from typing import Any

from _typeshed import Incomplete

from .exceptions import ValidationException as ValidationException
from .query import Q as Q
from .utils import AttrDict as AttrDict, AttrList as AttrList, DslBase as DslBase
from .wrappers import Range as Range

unicode: Incomplete

def construct_field(name_or_field: Incomplete, **params: Any) -> Incomplete: ...

class Field(DslBase):
    _type_name: str
    _type_shortcut: Incomplete
    _param_defs: Mapping[str, Mapping[str, bool | str]]
    name: str | None
    _coerce: bool
    _multi: bool
    _required: bool

    def __init__(self, multi: bool = False, required: bool = False, *args: Any, **kwargs: Any) -> None: ...
    def __getitem__(self, subfield: Incomplete) -> Incomplete: ...
    def _serialize(self, data: Incomplete) -> Incomplete: ...
    def _deserialize(self, data: Incomplete) -> Incomplete: ...
    def _empty(self) -> None: ...
    def empty(self) -> Incomplete | AttrList: ...
    def serialize(self, data: Incomplete) -> Incomplete | list[Incomplete]: ...
    def deserialize(self, data: Incomplete) -> Incomplete | None: ...
    def clean(self, data: Incomplete) -> Incomplete: ...
    def to_dict(self) -> Incomplete: ...

class CustomField(Field):
    name: str
    _coerce: bool

    def to_dict(self) -> Incomplete: ...

class Object(Field):
    name: str
    _coerce: bool
    _doc_class: Incomplete
    _mapping: Incomplete

    def __init__(
        self,
        doc_class: Incomplete | None = None,
        dynamic: Incomplete | None = None,
        properties: Incomplete | None = None,
        **kwargs: Any,
    ) -> None: ...
    def __getitem__(self, name: Incomplete) -> Incomplete: ...
    def __contains__(self, name: Incomplete) -> bool: ...
    def _empty(self) -> Incomplete: ...
    def _wrap(self, data: Incomplete) -> Incomplete: ...
    def empty(self) -> Incomplete | AttrList: ...
    def to_dict(self) -> Incomplete: ...
    def _collect_fields(self) -> Incomplete: ...
    def _deserialize(self, data: Incomplete) -> Incomplete: ...
    def _serialize(self, data: Incomplete) -> Incomplete | None: ...
    def clean(self, data: Incomplete) -> Incomplete | None: ...
    def update(self, other: Incomplete, update_only: bool = False) -> None: ...

class Nested(Object):
    name: str

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...

class Date(Field):
    name: str
    _coerce: bool
    _default_timezone: Incomplete | None

    def __init__(self, default_timezone: Incomplete | None = None, *args: Any, **kwargs: Any) -> None: ...
    def _deserialize(self, data: Incomplete) -> Incomplete: ...

class Text(Field):
    _param_defs: Mapping[str, Mapping[str, bool | str]]
    name: str

class SearchAsYouType(Field):
    _param_defs: Mapping[str, Mapping[str, bool | str]]
    name: str

class Keyword(Field):
    _param_defs: Mapping[str, Mapping[str, bool | str]]
    name: str

class ConstantKeyword(Keyword):
    name: str

class Boolean(Field):
    name: str
    _coerce: bool

    def _deserialize(self, data: Incomplete) -> bool: ...
    def clean(self, data: Incomplete) -> Incomplete: ...

class Float(Field):
    name: str
    _coerce: bool

    def _deserialize(self, data: Incomplete) -> float: ...

class DenseVector(Float):
    name: str

    def __init__(self, dims: Incomplete, **kwargs: Any) -> None: ...

class SparseVector(Field):
    name: str

class HalfFloat(Float):
    name: str

class ScaledFloat(Float):
    name: str

    def __init__(self, scaling_factor: Incomplete, *args: Any, **kwargs: Any) -> None: ...

class Double(Float):
    name: str

class RankFeature(Float):
    name: str

class RankFeatures(Field):
    name: str

class Integer(Field):
    name: str
    _coerce: bool

    def _deserialize(self, data: Incomplete) -> int: ...

class Byte(Integer):
    name: str

class Short(Integer):
    name: str

class Long(Integer):
    name: str

class Ip(Field):
    name: str
    _coerce: bool

    def _deserialize(self, data: Incomplete) -> Incomplete: ...
    def _serialize(self, data: Incomplete) -> str | None: ...

class Binary(Field):
    name: str
    _coerce: bool

    def clean(self, data: Incomplete) -> Incomplete: ...
    def _deserialize(self, data: Incomplete) -> Incomplete: ...
    def _serialize(self, data: Incomplete) -> Incomplete | None: ...

class GeoPoint(Field):
    name: str

class GeoShape(Field):
    name: str

class Completion(Field):
    _param_defs: Mapping[str, Mapping[str, bool | str]]
    name: str

class Percolator(Field):
    name: str
    _coerce: bool

    def _deserialize(self, data: Incomplete) -> Incomplete: ...
    def _serialize(self, data: Incomplete) -> Incomplete | None: ...

class RangeField(Field):
    _coerce: bool
    _core_field: Field | None

    def _deserialize(self, data: Incomplete) -> Incomplete | Range: ...
    def _serialize(self, data: Incomplete) -> dict[Incomplete, Incomplete] | None: ...

class IntegerRange(RangeField):
    name: str
    _core_field: Integer

class FloatRange(RangeField):
    name: str
    _core_field: Float

class LongRange(RangeField):
    name: str
    _core_field: Long

class DoubleRange(RangeField):
    name: str
    _core_field: Double

class DateRange(RangeField):
    name: str
    _core_field: Date

class IpRange(Field):
    name: str

class Join(Field):
    name: str

class TokenCount(Field):
    name: str

class Murmur3(Field):
    name: str
