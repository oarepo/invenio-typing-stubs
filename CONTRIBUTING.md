# Contributing

Contributions are welcome, and they are greatly appreciated! Every little bit helps, and credit will always be given.

**The most useful contribution is a report of a wrong type.** You do not have to know how to fix it.

## Types of contributions

### Report wrong types

Report them at <https://github.com/oarepo/invenio-typing-stubs/issues>. Please include:

- A few lines of code that show the problem, and the message of the type checker.
- The type checker and its version.
- The versions of `oarepo-invenio-typing-stubs` and `invenio-app-rdm`.
- If you know it: the place in the source of Invenio that shows what the type should be.

### Fix types

Look through the issues, or fix what you have come across yourself. See below for how to do it.

### Improve the documentation

`README.md` is for users of the stubs, and `data/README.md` explains where the types come from.

## Do not edit the stubs

**All files in `src/` are generated.** A change there would be lost, and stops the next build. Put corrections into [data/overrides/overrides.pyi](data/overrides/overrides.pyi) instead, which wins over everything else:

```python
from uuid import UUID

from flask_principal import Identity
from rpte_types import module, rule

with module("invenio_records.api"):
    class Record:
        def get_record(cls, id_: UUID | str): ...  # only what you want to change

with module("invenio_*"):
    rule["*(identity)"] = Identity  # all parameters with this name
```

### Which type is the right one?

**The source of the original Invenio decides**, not the code of one application, and not a patched version.

- **Parameters are wide.** If the source accepts a value, the type accepts it, too. The same goes for whatever a subclass is meant to override.
- **What is returned is specific**, so that editors can help and mistakes are found.
- **`Any` only if the type really depends** on the subclass or on the configuration.

## Get started

You need [uv](https://docs.astral.sh/uv/) and Python 3.12 or later.

1. Fork the repository on GitHub, and clone your fork:

   ```console
   git clone git@github.com:your_name_here/invenio-typing-stubs.git
   cd invenio-typing-stubs
   ```

2. Create a branch:

   ```console
   git checkout -b name-of-your-fix
   ```

3. Change `data/overrides/overrides.pyi`. Add code that had a wrong message before to [tests/usage.py](tests/usage.py), so that it stays fixed. A mistake that ty has to find gets a comment such as `# ty: ignore[missing-argument]`.

4. Build the stubs:

   ```console
   ./build.sh
   ```

   This installs the latest InvenioRDM into `.venv`, and takes a few minutes. Nothing is sent to the language model.

   The generator, [rust-python-types-extractor](https://github.com/oarepo/rust-python-types-extractor), is not public yet. **If you have no access to it, leave this step out** and say so in the pull request. We will build the stubs then.

5. Run the tests. They check the stubs, and the code in `tests/usage.py`:

   ```console
   ./run.sh test
   ```

   The first run installs InvenioRDM into `.venv`, if `build.sh` has not done so.

6. Commit your changes, push the branch, and open a pull request on GitHub.

To see where a type comes from, look for it in `.temp/explanations.txt` after a build.

## Pull request guidelines

1. Each corrected type comes with a line in `tests/usage.py`, if it is something that applications use.
2. The pull request says which source of Invenio shows that the new type is right.
3. The stubs are built with the change, if you have access to the generator. They belong in the same pull request.
4. The tests pass.

## For maintainers

- **New recordings** go into `data/rpte-types` or `data/test-types`. `./merge.sh` merges them, see [data/README.md](data/README.md).
- **Types that are right for every Invenio** and need more than a few lines belong into the [generator](https://github.com/oarepo/rust-python-types-extractor/tree/main/generator/src/rpte_stubs/configs/invenio). To build with changes there that are not pushed yet: `RPTE_REPO=~/path/to/generator ./build.sh`.
- **To release**, publish a release on GitHub with the tag `v<version>`, targeting the branch. If the tests pass, the workflow sets `version` in `pyproject.toml`, commits it to that branch and uploads the package to PyPI.

## License

By contributing, you agree that your contributions will be licensed under the terms of the [MIT License](LICENSE).
