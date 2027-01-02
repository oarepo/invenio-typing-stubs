# Written by rpte-stubs. Put changes into stubs.toml, not here. 8e94b02b74e1f342
from collections.abc import Callable, Iterator
from typing import Any, NotRequired, type_check_only

from flask_principal import AnonymousIdentity, Identity
from invenio_access.permissions import Permission
from invenio_i18n import gettext as _
from invenio_records_resources.services.errors import QuerystringValidationError as QuerystringValidationError
from luqum.tree import Phrase, SearchField, Word
from luqum.visitor import TreeTransformer
from typing_extensions import TypedDict

type _SearchContext = _SearchKeys | dict[str, Any]

@type_check_only
class _SearchKeys(TypedDict, extra_items=Any):
    identity: Identity | AnonymousIdentity
    field_value_mapper: NotRequired[Any]

class FieldValueMapper:
    _word_fun: Callable[[Word], Word | Phrase]
    _phrase_fun: Callable[[Phrase], Phrase | Word] | None

    def __init__(
        self,
        term_name: str,
        word: Callable[[Word], Word | Phrase] | None = None,
        phrase: Callable[[Phrase], Phrase | Word] | None = None,
    ) -> None: ...
    @property
    def term_name(self) -> str: ...
    def map_word(self, node: Word, **kwargs: Any) -> Phrase | Word: ...
    def map_phrase(self, node: Phrase, **kwargs: Any) -> Phrase | Word: ...

class RestrictedTerm:
    permission: Permission

    def __init__(self, permission: Permission) -> None: ...
    def allows(self, identity: Identity) -> bool: ...

class RestrictedTermValue:
    permission: Permission
    _word_fun: Callable[[Word], Word]
    _phrase_fun: Callable[[Phrase], Phrase] | None

    def __init__(
        self,
        permission: Permission,
        word: Callable[[Word], Word] | None = None,
        phrase: Callable[[Phrase], Phrase] | None = None,
    ) -> None: ...
    def map_word(self, node: Word, context: _SearchContext, **kwargs: Any) -> Word: ...
    def map_phrase(self, node: Phrase, context: _SearchContext, **kwargs: Any) -> Phrase: ...

class SearchFieldTransformer(TreeTransformer):
    _mapping: dict[str, FieldValueMapper | RestrictedTerm | RestrictedTermValue | str]
    _allow_list: set[FieldValueMapper | str]

    def __init__(
        self,
        mapping: dict[str, FieldValueMapper | RestrictedTerm | RestrictedTermValue | str],
        allow_list: set[FieldValueMapper | str],
        *args: Any,
        **kwargs: Any,
    ) -> None: ...
    def visit_search_field(self, node: SearchField, context: _SearchContext) -> Iterator[SearchField]: ...
    def visit_word(self, node: Word, context: _SearchContext) -> Iterator[Word]: ...
    def visit_phrase(self, node: Phrase, context: _SearchContext) -> Iterator[Phrase]: ...
