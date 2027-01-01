# Written by rpte-stubs. Put changes into stubs.toml, not here. 4cf5c36d37e0bdb6
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_banners.utils import style_category

BANNERS_CATEGORIES: list[tuple[str, LazyString]]

BANNERS_CATEGORIES_TO_STYLE = style_category

BANNERS_SEARCH: dict[str, list[str]]
BANNERS_SORT_OPTIONS: dict[str, dict[str, Any]]
