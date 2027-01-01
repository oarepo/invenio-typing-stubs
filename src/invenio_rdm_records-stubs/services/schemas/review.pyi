# Written by rpte-stubs. Put changes into stubs.toml, not here. 003c9bdda18fa716
from typing import Any

from marshmallow import post_dump, pre_load

class CleanReviewMixin:
    @pre_load
    def clean_review(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
    @post_dump()
    def pop_review_if_none(self, data: dict[str, Any], many: bool, **kwargs: Any) -> dict[str, Any]: ...
