# Written by rpte-stubs. Put changes into stubs.toml, not here. 77782a261fcf0b85
from typing import Any, Callable, Iterable, Union

from marshmallow import validate

class LazyOneOf(validate.OneOf):
    _labels: Any
    error: str

    def __init__(
        self,
        choices: Union[Iterable, Callable[[], Iterable]],
        labels: Union[Iterable[str], Callable[[], Iterable], None] = None,
        *,
        error: Union[str, None] = None,
    ) -> None: ...
    @property
    def choices(self) -> Iterable: ...
    @property
    def choices_text(self) -> str: ...
    @property
    def labels(self) -> Iterable[str]: ...
    @property
    def labels_text(self) -> str: ...
