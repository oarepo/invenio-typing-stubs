# Data for generating the stubs

Invenio has no type annotations, so its types have to be found in other ways. This directory has what was found by running InvenioRDM and by asking a language model. [rust-python-types-extractor](https://github.com/oarepo/rust-python-types-extractor) (`rpte`) reads it together with the source of Invenio, and writes the `.pyi` stubs.

It is only needed to generate the stubs again. Type checkers do not use it.

| | What it is | How much the generator trusts it |
|---|---|---|
| `rpte-types/` | types seen in a running InvenioRDM | most |
| `test-types/` | types seen in the test suites of the Invenio packages | less: only for what is still open after `rpte-types` |
| `guesses.jsonl` | answers of a language model | least: only for what nothing else could tell |

Types written by hand win over all of these. They are not here, but [in `rpte`](https://github.com/oarepo/rust-python-types-extractor/tree/main/generator/src/rpte_stubs/configs/invenio).

The recordings are from December 30, 2026 to January 2, 2027, made with Python 3.14. The language model finished on January 1, 2027. The main packages in `rpte-types` were `invenio-app-rdm` 15.0.0b10, `invenio-rdm-records` 38.2.0, `invenio-records-resources` 11.3.0 and `flask-resources` 1.3.2. The tests ran on the main branches of that time.

## The recordings: `rpte-types` and `test-types`

The recorder of `rpte` wrote one file for each Python process, named `<process id>-<time>.jsonl`. They cover `invenio_*`, `flask_resources`, `idutils` and `flask_principal`, and `rpte-types` also `marshmallow_utils` and `opensearch_dsl`. Single files mean nothing: always use all of them together.

- **`rpte-types`** comes from using a real instance: the web application, its workers, the `invenio` commands and the end-to-end tests in the browser.
- **`test-types`** comes from the test suites, which reach more code. But tests also pass things that a real program never would, so they are kept apart.

**They have only names and types, never values**, so there is no content of any record or user in them. Each line is one JSON object:

```json
{"k":"param","m":"app.db","q":"User.load","l":12,"c":["app.db","Admin"],"n":"key","t":["builtins","int"]}
```

This says: in module `app.db`, the function `User.load` in line 12 was called on an `Admin`, and its parameter `key` was an `int`.

| Key | Meaning |
|---|---|
| `k` | the kind: `param`, `return`, `yield`, `attr` (attribute of an object), `var` (variable of a class or module), `class` (a class with its parents) or `alias` (a variable that holds a generated class) |
| `m`, `q` | the module, and the class or function in it |
| `l` | first line of the function |
| `c` | the class it was called on |
| `n` | name of the parameter, attribute or variable |
| `t` | the type. Containers have the types of their items: `["builtins","list",[[["builtins","str"]]]]` is `list[str]` |
| `mro` | the parents of a class |

Since the line numbers belong to the versions above, recordings fit best to these. After a larger upgrade, record again.

## The guesses: `guesses.jsonl`

For places that the recordings left open, the model `deepseek-thinking`, run by e-INFRA CZ, was asked. It saw the source and the types known so far. One line for each place:

```json
{"slot": "invenio_administration.views.base:AdminFormView.get(pid_value)", "type": "str | None", "model": "deepseek-thinking", "source": "fda1063dd6207c17"}
```

| Key | Meaning |
|---|---|
| `slot` | the place: `module:function(parameter)`, `module:function()` for what it returns, or `module:Class.attribute` |
| `type` | the answer, or `null` if the model could not tell |
| `source` | a hash of the function. If its code changes, the guess is no longer used |
| `seen` | only for `null`: a hash of what the model was shown. It is asked again once more is known |

**Keep this file.** It took many hours to make, and another run would give other answers. It can be edited: correct a wrong type, or delete a line to have it asked again.

## Generating the stubs

You need [uv](https://docs.astral.sh/uv/), a clone of `rpte`, and a virtualenv with InvenioRDM in the versions above, since the generator reads the source from there. It never runs Invenio.

**1.** Create `stubs.toml` in an empty directory outside of this repository, and change the paths:

```toml
venv = "/path/to/instance/.venv"
packages = ["invenio_*", "flask_resources", "idutils", "flask_principal", "marshmallow_utils", "opensearch_dsl"]
exclude = ["*.alembic", "*.alembic.*"]
recorded = ["/path/to/invenio-typing-stubs/data/rpte-types"]
tested = ["/path/to/invenio-typing-stubs/data/test-types"]
types = ["rpte_stubs.configs:invenio"]
plugins = ["rpte_stubs.llm:LLM"]
out = "stubs"

[options."rpte_stubs.llm:LLM"]
base_url = "https://llm.ai.e-infra.cz/v1/"
model = "deepseek-thinking"
token_file = "~/.einfra_llm.token"
modules = ["invenio_*"]
guesses = "/path/to/invenio-typing-stubs/data/guesses.jsonl"
```

**2.** Run this in the same directory. It takes less than a minute:

```sh
/path/to/rpte/gen_stubs.sh --offline
```

The stubs are then in `stubs/`. `--offline` uses only the guesses that are here and sends nothing, so you need no token. Without it, the generator asks the model about what is still open, **which sends source code to that service**, and adds the answers to `guesses.jsonl`.

To see where a type comes from, such as `measured` (`rpte-types`), `tested` or `llm`:

```sh
/path/to/rpte/gen_stubs.sh --offline --explain "invenio_rdm_records.records.api:RDMRecord.*"
```

How to record more is described in the [README of `rpte`](https://github.com/oarepo/rust-python-types-extractor#running). Add new files to `rpte-types` or `test-types`; nothing has to be replaced.
