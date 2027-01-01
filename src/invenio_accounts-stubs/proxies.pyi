# Written by rpte-stubs. Put changes into stubs.toml, not here. 8422a9b9a3aeac6e
from flask_security.core import _SecurityState
from invenio_accounts.datastore import SessionAwareSQLAlchemyUserDatastore
from invenio_accounts.ext import InvenioAccounts

from .api import DBUsersChangeHistory as DBUsersChangeHistory

current_accounts: InvenioAccounts
current_security: _SecurityState
current_datastore: SessionAwareSQLAlchemyUserDatastore

def get_db_change_history() -> DBUsersChangeHistory: ...

current_db_change_history: DBUsersChangeHistory
