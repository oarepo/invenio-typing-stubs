# Written by rpte-stubs. Put changes into stubs.toml, not here. f5e21578baa1d189
from collections.abc import Callable

from werkzeug.datastructures.file_storage import FileStorage
from werkzeug.datastructures.structures import ImmutableMultiDict
from werkzeug.formparser import FormDataParser as WerkzeugFormDataParser
from werkzeug.wsgi import LimitedStream

class FormDataParser(WerkzeugFormDataParser):
    def get_parse_func(
        self, mimetype: str, options: dict[str, str]
    ) -> (
        Callable[
            [WerkzeugFormDataParser, LimitedStream, str, int | None, dict[str, str]],
            tuple[LimitedStream, ImmutableMultiDict[str, str], ImmutableMultiDict[str, FileStorage]],
        ]
        | None
    ): ...
    def parse(
        self, stream: LimitedStream, mimetype: str, content_length: int, options: dict[str, str] | None = None
    ) -> tuple[LimitedStream, ImmutableMultiDict, ImmutableMultiDict]: ...
