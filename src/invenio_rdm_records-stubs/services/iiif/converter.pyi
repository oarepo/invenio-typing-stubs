# Written by rpte-stubs. Put changes into stubs.toml, not here. 20aaa4b6d269d5b9
from collections.abc import Mapping
from io import BufferedIOBase
from typing import Any, BinaryIO

from _typeshed import Incomplete

type _JSON = dict[str, Any]

HAS_VIPS: bool

class ImageConverter:
    default_params: Mapping[str, int | str]

    def __init__(self, params: _JSON | None = None) -> None: ...
    @property
    def params(self) -> _JSON | Mapping[str, int | str]: ...
    def convert(self, in_stream: BufferedIOBase, out_stream: BufferedIOBase) -> bool: ...

class PyVIPSImageConverter(ImageConverter):
    default_params: Mapping[str, int | str]

    @staticmethod
    def fp_source(input_file: BinaryIO) -> Incomplete: ...
    @staticmethod
    def fp_target(output_file: BinaryIO) -> Incomplete: ...
    def convert(self, in_stream: BinaryIO, out_stream: BinaryIO) -> bool | None: ...
