# Written by rpte-stubs. Put changes into stubs.toml, not here. cb6a82579fea00f6
from typing import Any

from flask_babel.speaklater import LazyString
from markupsafe import Markup
from wtforms.fields.choices import SelectField

class SelectSUI(object):
    multiple: bool

    def __init__(self, multiple: bool = False) -> None: ...
    def __call__(self, field: SelectField, **kwargs: Any) -> Markup: ...
    @classmethod
    def render_option(cls, value: str, label: LazyString, selected: bool, **kwargs: Any) -> Markup: ...
