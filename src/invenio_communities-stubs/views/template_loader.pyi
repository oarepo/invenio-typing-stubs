# Written by rpte-stubs. Put changes into stubs.toml, not here. 5d5f37b2e450eac3
from flask.app import Flask
from flask.templating import DispatchingJinjaLoader
from invenio_app.helpers import ThemeJinjaLoader
from invenio_files_rest.app import Flask as _Flask
from jinja2 import ChoiceLoader
from werkzeug.utils import cached_property

class CommunityThemeJinjaLoader(ThemeJinjaLoader):
    brand: str

    def __init__(self, app: Flask, loader: DispatchingJinjaLoader, brand: str) -> None: ...
    @cached_property
    def prefixes(self) -> list[str]: ...

class CommunityThemeChoiceJinjaLoader(ChoiceLoader):
    app: _Flask

    def __init__(self, brand: str) -> None: ...
