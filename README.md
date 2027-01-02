# oarepo-invenio-typing-stubs

Type stubs for [InvenioRDM](https://inveniordm.docs.cern.ch/) and the Invenio packages it is made of. With them, type checkers and editors know what Invenio's functions take and return, although Invenio itself has nearly no type annotations.

They cover about 50 `invenio_*` packages, and `flask_resources`, `flask_principal`, `idutils`, `marshmallow_utils` and `opensearch_dsl`. They are meant as a temporary solution until Invenio has types of its own.

## Installation

Only development needs them, so add them to the development dependencies:

```sh
uv add --dev oarepo-invenio-typing-stubs
```

or `pip install oarepo-invenio-typing-stubs`. There is nothing to import or configure: type checkers find the stubs by themselves. They contain no code that runs.

## What is supported

| | |
|---|---|
| Invenio | Made from InvenioRDM 15 (beta). InvenioRDM 14 has the same parameters in over 99 % of the functions, so most of it fits there too |
| Python | 3.12 or later in the environment where the type checker runs |
| [ty](https://docs.astral.sh/ty/) | Yes, each release is checked with it |
| [pyright](https://microsoft.github.io/pyright/) and Pylance | Works, but is not checked for each release |
| [mypy](https://mypy.readthedocs.io/) | Mostly, see below |

### Settings that you probably want

**ty:** Invenio expects subclasses to replace attributes with narrower ones, as `config: MyServiceConfig`. By default, ty reports that. In `pyproject.toml`:

```toml
[tool.ty.rules]
incompatible-mutable-override = "ignore"
```

**mypy** does not accept an attribute of an object as a parent class. So it reports each database model, also with other stubs for Flask-SQLAlchemy:

```python
class MyModel(db.Model, RecordMetadataBase):  # type: ignore[name-defined]
    __tablename__ = "my_metadata"
```

## How much you can rely on them

Types were mostly not written by hand. They come, in this order, from:

1. **Types written by hand**, about a fifth: for what recordings cannot show, such as what a subclass may override.
2. **Recordings** of a running InvenioRDM and of the test suites of the Invenio packages, more than half.
3. **The source**, such as default values.
4. **Guesses of a language model**, about a tenth. They fill what nothing else could tell, and nobody has confirmed them.

So some types are wrong, and some are too narrow: a parameter may accept more than was ever recorded. **If your code works, but a type checker complains, [please tell us](https://github.com/oarepo/invenio-typing-stubs/issues/new).** Until it is fixed, `# type: ignore` or `typing.cast()` helps.

Some things are `Any` on purpose, because they depend on your own configuration. For example, `MyRecord.pid.resolve()` returns an object of whatever class has the field. An annotation gives you the types back:

```python
record: RDMRecord = RDMRecord.pid.resolve(pid_value)
```

A few classes exist only in the stubs and are marked with `@type_check_only`. `RDMRecordItem` and `RDMDraftItem` say which record is in a `RecordItem`. Import them only for the type checker, otherwise your program fails with an `ImportError`, which type checkers do not report:

```python
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from invenio_rdm_records.services.results import RDMRecordItem
```

## Upgrading from 0.1

The stubs of version 0.1 were written by other means, and 1.0 replaces all of them. **Expect new messages**, as the types are more specific now. In our own libraries, there were about 200 in 24 packages at first. Typical ones:

- **`None` is reported** where Invenio can really return it.
- **A result has the type that Invenio returns**, for example `ParentRecord` for `record.parent`. If your record has another class there, say so with an annotation or `cast()`.
- **Casts and `ignore` comments became superfluous**, which ty reports as warnings.

To upgrade later, keep `oarepo-invenio-typing-stubs<1`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). What the stubs are generated from is described in [data/README.md](data/README.md).

## License

[MIT](LICENSE). Copyright (C) 2025-2027 CESNET z.s.p.o.
