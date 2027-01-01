# Written by rpte-stubs. Put changes into stubs.toml, not here. 165d3bc92821731d
from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _

class InvalidCreator(Exception):
    description: LazyString

class OpenRequestAlreadyExists(Exception):
    description: LazyString
