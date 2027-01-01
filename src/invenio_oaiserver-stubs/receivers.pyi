# Written by rpte-stubs. Put changes into stubs.toml, not here. a838bac4e010ec6e
from invenio_oaiserver.models import OAISet
from sqlalchemy.engine.base import Connection
from sqlalchemy.orm.mapper import Mapper

from .percolator import _delete_percolator as _delete_percolator, _new_percolator as _new_percolator

def after_insert_oai_set(mapper: Mapper, connection: Connection, target: OAISet) -> None: ...
def after_update_oai_set(mapper: Mapper, connection: Connection, target: OAISet) -> None: ...
def after_delete_oai_set(mapper: Mapper, connection: Connection, target: OAISet) -> None: ...
