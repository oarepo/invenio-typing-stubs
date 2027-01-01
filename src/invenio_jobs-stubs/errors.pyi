# Written by rpte-stubs. Put changes into stubs.toml, not here. 21eb1e0b489babe5
class TaskExecutionPartialError(Exception):
    message: str
    errored_entries_count: int

    def __init__(self, message: str = "The task was executed with errors.", errored_entries_count: int = 0) -> None: ...

class TaskExecutionError(Exception):
    message: str

    def __init__(self, message: str = "The task was executed with errors.") -> None: ...
