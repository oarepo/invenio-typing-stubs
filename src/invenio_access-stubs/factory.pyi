# Written by rpte-stubs. Put changes into stubs.toml, not here. 2844320a04beacf0
from functools import partial

from flask_principal import Need
from invenio_access.permissions import _Need

def action_factory(name: str, parameter: bool = False) -> Need | partial[_Need]: ...
