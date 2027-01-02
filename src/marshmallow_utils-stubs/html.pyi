# Written by rpte-stubs. Put changes into stubs.toml, not here. 2764612345d4c97b
UNWANTED_CHARS: set[str]
ALLOWED_HTML_TAGS: list[str]
ALLOWED_HTML_ATTRS: dict[str, list[str]]
ALLOWED_CSS_STYLES: list[str]

def strip_html(value: str) -> str: ...
def sanitize_html(
    value: str,
    tags: list[str] | None = None,
    attrs: dict[str, list[str]] | None = None,
    css_styles: list[str] | None = None,
) -> str: ...
def is_valid_xml_char(char: str) -> bool: ...
def sanitize_unicode(value: str, unwanted_chars: set[str] | None = None) -> str: ...
