# Written by rpte-stubs. Put changes into stubs.toml, not here. 29d83bb945f537a5
from collections import namedtuple
from functools import partial

_Need = namedtuple("Need", ["method", "signer_id", "pid_value", "file_key", "permission"])

RATNeed: partial[_Need]
