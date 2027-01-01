# Written by rpte-stubs. Put changes into stubs.toml, not here. 4d40969d30ccb7a5
from blinker.base import NamedSignal, Namespace as _Namespace

_signals: _Namespace
before_record_insert: NamedSignal
after_record_insert: NamedSignal
before_record_update: NamedSignal
after_record_update: NamedSignal
before_record_delete: NamedSignal
after_record_delete: NamedSignal
before_record_revert: NamedSignal
after_record_revert: NamedSignal
