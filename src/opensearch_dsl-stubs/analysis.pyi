# Written by rpte-stubs. Put changes into stubs.toml, not here. f7d1c6533775d572
from collections.abc import Callable, Mapping
from typing import Any

from _typeshed import Incomplete
from opensearchpy.client import OpenSearch

from .connections import get_connection as get_connection
from .utils import AttrDict as AttrDict, DslBase as DslBase, merge as merge

type _Client = OpenSearch | str

__all__ = ["tokenizer", "analyzer", "char_filter", "token_filter", "normalizer"]

class AnalysisBase(object):
    @classmethod
    def _type_shortcut(
        cls, name_or_instance: Incomplete, type: Incomplete | None = None, **kwargs: Any
    ) -> Incomplete: ...

class CustomAnalysis(object):
    name: str
    _builtin_type: Incomplete
    _name: Incomplete

    def __init__(self, filter_name: Incomplete, builtin_type: str = "custom", **kwargs: Any) -> None: ...
    def to_dict(self) -> Incomplete: ...
    def get_definition(self) -> Incomplete: ...

class CustomAnalysisDefinition(CustomAnalysis):
    def get_analysis_definition(self) -> dict[Incomplete, Incomplete]: ...

class BuiltinAnalysis(object):
    name: str
    _name: Incomplete

    def __init__(self, name: Incomplete) -> None: ...
    def to_dict(self) -> Incomplete: ...

class Analyzer(AnalysisBase, DslBase):
    _type_name: str
    name: Incomplete | None

class BuiltinAnalyzer(BuiltinAnalysis, Analyzer):
    def get_analysis_definition(self) -> dict[Incomplete, Incomplete]: ...

class CustomAnalyzer(CustomAnalysisDefinition, Analyzer):
    _param_defs: Mapping[str, Mapping[str, bool | str]]

    def simulate(
        self,
        text: Incomplete,
        using: _Client | None = "default",
        explain: bool = False,
        attributes: Incomplete | None = None,
    ) -> AttrDict: ...

class Normalizer(AnalysisBase, DslBase):
    _type_name: str
    name: Incomplete | None

class BuiltinNormalizer(BuiltinAnalysis, Normalizer):
    def get_analysis_definition(self) -> dict[Incomplete, Incomplete]: ...

class CustomNormalizer(CustomAnalysisDefinition, Normalizer):
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class Tokenizer(AnalysisBase, DslBase):
    _type_name: str
    name: Incomplete | None

class BuiltinTokenizer(BuiltinAnalysis, Tokenizer): ...
class CustomTokenizer(CustomAnalysis, Tokenizer): ...

class TokenFilter(AnalysisBase, DslBase):
    _type_name: str
    name: str | None

class BuiltinTokenFilter(BuiltinAnalysis, TokenFilter): ...
class CustomTokenFilter(CustomAnalysis, TokenFilter): ...

class MultiplexerTokenFilter(CustomTokenFilter):
    name: str

    def get_definition(self) -> Incomplete: ...
    def get_analysis_definition(self) -> dict[Incomplete, Incomplete]: ...

class ConditionalTokenFilter(CustomTokenFilter):
    name: str

    def get_definition(self) -> Incomplete: ...
    def get_analysis_definition(self) -> dict[Incomplete | str, Incomplete | dict[Incomplete, Incomplete]]: ...

class CharFilter(AnalysisBase, DslBase):
    _type_name: str
    name: Incomplete | None

class BuiltinCharFilter(BuiltinAnalysis, CharFilter): ...
class CustomCharFilter(CustomAnalysis, CharFilter): ...

analyzer: Callable[..., Incomplete]
tokenizer: Callable[..., Incomplete]
token_filter: Callable[..., Incomplete]
char_filter: Callable[..., Incomplete]
normalizer: Callable[..., Incomplete]
