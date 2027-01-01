# Written by rpte-stubs. Put changes into stubs.toml, not here. b29dc69f6ba52dc5
from invenio_assets.webpack import WebpackThemeBundle
from werkzeug.local import LocalProxy

def build_static_path(subpath: str) -> LocalProxy: ...

theme: WebpackThemeBundle
