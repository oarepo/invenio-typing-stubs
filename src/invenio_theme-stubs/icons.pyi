# Written by rpte-stubs. Put changes into stubs.toml, not here. 46d4aa2c00dedae0
from typing import Any

class ThemeIcons:
    _app_themes: list[str]
    _theme_icons: dict[str, dict[str, str]]

    def __init__(self, app_themes: list[str], theme_icons: dict[str, dict[str, str]]) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
    def __getitem__(self, key: str) -> str: ...
