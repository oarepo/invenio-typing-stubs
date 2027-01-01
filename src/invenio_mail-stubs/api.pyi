# Written by rpte-stubs. Put changes into stubs.toml, not here. f252d053646a39a9
from typing import Any

from flask_mail import Message

class TemplatedMessage(Message):
    def __init__(
        self,
        template_body: str | None = None,
        template_html: str | None = None,
        ctx: dict[str, str] | None = None,
        **kwargs: Any,
    ) -> None: ...
