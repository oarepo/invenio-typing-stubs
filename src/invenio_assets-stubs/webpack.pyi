# Written by rpte-stubs. Put changes into stubs.toml, not here. 04e6fb03846f391b
from typing import Any

from flask_webpackext import WebpackBundle as WebpackBundle
from flask_webpackext.bundle import WebpackBundle as _WebpackBundle
from flask_webpackext.manifest import JinjaManifest, JinjaManifestLoader
from flask_webpackext.project import WebpackBundleProject as _WebpackBundleProject
from invenio_base.utils import obj_or_import_string as obj_or_import_string
from markupsafe import Markup
from pywebpack import ManifestEntry

webpack_project: _WebpackBundleProject
rspack_project: _WebpackBundleProject
project: _WebpackBundleProject

class WebpackThemeBundle(object):
    default: str
    themes: dict[str, _WebpackBundle]

    def __init__(
        self, import_name: str, folder: str, default: str | None = None, themes: dict[str, dict[str, Any]] | None = None
    ) -> None: ...
    @property
    def _active_theme_bundle(self) -> _WebpackBundle: ...
    def __getattr__(self, attr: str) -> Any: ...

class UniqueJinjaManifestEntry(ManifestEntry):
    def __html__(self) -> Markup: ...

class UniqueJinjaManifestLoader(JinjaManifestLoader):
    def __init__(
        self, manifest_cls: type[JinjaManifest] = ..., entry_cls: type[UniqueJinjaManifestEntry] = ...
    ) -> None: ...
