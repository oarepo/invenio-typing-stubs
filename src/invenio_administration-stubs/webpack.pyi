# Written by rpte-stubs. Put changes into stubs.toml, not here. 251744e9d4d3cdce
from invenio_assets.webpack import WebpackThemeBundle as WebpackThemeBundle
from werkzeug.local import LocalProxy

def build_static_path(subpath: str) -> LocalProxy: ...

theme: WebpackThemeBundle
