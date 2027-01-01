# Written by rpte-stubs. Put changes into stubs.toml, not here. 16c68f8eefae1262
class AccessSettings:
    allow_user_requests: bool
    allow_guest_requests: bool
    accept_conditions_text: str | None
    secret_link_expiration: int

    def __init__(self, settings_dict: dict[str, bool | int | str | None]) -> None: ...
    def dump(self) -> dict[str, bool | int | str | None]: ...
    def __repr__(self) -> str: ...
