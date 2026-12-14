# CHANGELOG


## v2.0.2 (2026-12-14)

### Bug Fixes

- Clarify test-count and metric documentation
  ([`a360807`](https://github.com/anogowski/pytest-item-dict/commit/a36080769ad7bd647697910fa83db19dcac87302))

Correct the documented caching and independent metric options and explain collection and reporting
  invariants.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>

### Documentation

- Clarify hierarchy and reporting behavior
  ([`d42512b`](https://github.com/anogowski/pytest-item-dict/commit/d42512bf21fd14215d0f9d73511a18a3977047e4))

Add educational comments and update package documentation.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>

- Explain hierarchy and reporting internals
  ([`265f895`](https://github.com/anogowski/pytest-item-dict/commit/265f89592117ed17395caac24a2ad40a0df9e688))

Clarify hierarchy traversal, pytest hook timing, and test aggregation.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>


## v2.0.1 (2026-12-14)

### Bug Fixes

- Correct and expand NumPy API docstrings
  ([`bb11e1f`](https://github.com/anogowski/pytest-item-dict/commit/bb11e1f6fc128386f7d6fb2dd8d93af8ab896346))

Correct hierarchy and aggregation descriptions and document the package, tests, and examples with
  NumPy-style docstrings.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>


## v2.0.0 (2026-12-14)

### Bug Fixes

- Dev workflow
  ([`9b67306`](https://github.com/anogowski/pytest-item-dict/commit/9b673068f968a4e1991570f8668fa0e0a6e62e97))

- Linting check
  ([`3b23358`](https://github.com/anogowski/pytest-item-dict/commit/3b23358afbb332d95dfad866c4571109007a0635))

### Build System

- Manage pytest compatibility with uv
  ([`7271ba3`](https://github.com/anogowski/pytest-item-dict/commit/7271ba38f938b7b6ee785dc967392f0f1707def6))

Declare the XML dependency and test Python 3.11 through 3.15 with pytest 9.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>

### Continuous Integration

- Retry release after approving semantic-release action
  ([`68b9fe0`](https://github.com/anogowski/pytest-item-dict/commit/68b9fe0ab76f5bbf1c81275ec2a890fc2e2195fd))

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>

- Run compatibility checks and releases with uv
  ([`a101bca`](https://github.com/anogowski/pytest-item-dict/commit/a101bcac066dde5a9863c88dca77871b9cbccef2))

Preserve semantic releases while testing before publication and deploying documentation from locked
  dependencies.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>

### Features

- Major fixes and adding tests
  ([`1be573f`](https://github.com/anogowski/pytest-item-dict/commit/1be573fc2d0b1da107c90b2ee5c3d1151f23e523))

- Merge development compatibility updates
  ([`8ea13f3`](https://github.com/anogowski/pytest-item-dict/commit/8ea13f3f8a02d7c96804c470677306d684b7b083))

BREAKING CHANGE: Require pytest 9.0.2 or newer and Python 3.11 or newer.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>

# Conflicts: #	.github/RELEASING.md #	.github/workflows/deploy-docs.yml #	.github/workflows/dev.yml
  #	.github/workflows/publish-to-test-pypi.yml #	README.rst #	docs/examples.md #	docs/index.md
  #	examples/output/reports/collect_hierarchy.json #	examples/output/reports/collect_hierarchy.xml
  #	examples/output/reports/test_hierarchy.json #	examples/output/reports/test_hierarchy.xml
  #	examples/output/reports/test_unexecuted_hierarchy.json
  #	examples/output/reports/test_unexecuted_hierarchy.xml #	examples/pyproject.toml #	mkdocs.yml
  #	pyproject.toml #	requirements.txt #	src/pytest_item_dict/collect_dict.py
  #	src/pytest_item_dict/item_dict_enums.py #	src/pytest_item_dict/plugin.py
  #	src/pytest_item_dict/test_dict.py #	tests/test_item_dict.py #	tox.ini

### Breaking Changes

- Require pytest 9.0.2 or newer and Python 3.11 or newer.


## v0.5.2 (2024-10-29)


## v0.5.1 (2024-10-29)


## v0.5.0 (2024-10-28)


## v1.3.7 (2026-05-22)


## v1.3.6 (2026-05-22)

### Bug Fixes

- Add more experimental versions, support python 3.14 and 3.15
  ([`c011605`](https://github.com/anogowski/pytest-item-dict/commit/c011605edc15cd947a36f51fa9dbc4d7e6f64a36))

- Remove 3.15 official support, update examples
  ([`e325417`](https://github.com/anogowski/pytest-item-dict/commit/e3254170d08801b4345a3e3f6c6fa79ff45f6e7d))


## v1.3.5 (2026-05-22)


## v1.3.4 (2026-05-22)

### Bug Fixes

- Add documentation and changelog links
  ([`b650990`](https://github.com/anogowski/pytest-item-dict/commit/b6509903d88eeccb8068921c6290dfc4fbf47f41))

- Add experimental python versions
  ([`46fee61`](https://github.com/anogowski/pytest-item-dict/commit/46fee6198b890d78a80bb2a83bfcc535fd5df650))


## v1.3.3 (2026-05-22)

### Bug Fixes

- Update readme and project status
  ([`32c7638`](https://github.com/anogowski/pytest-item-dict/commit/32c7638de52def6ddc5d6a34488ef399b6b005a6))


## v1.3.2 (2026-05-22)

### Bug Fixes

- Pytester tests
  ([`ef3b53e`](https://github.com/anogowski/pytest-item-dict/commit/ef3b53e8f4299267915cdb05c004e6ca08c484e7))


## v1.3.1 (2026-05-22)

### Bug Fixes

- Count_tests sets @tests on all non-leaf nodes
  ([`fa2f485`](https://github.com/anogowski/pytest-item-dict/commit/fa2f48502f75468acad9ff12516f62b77acf6a66))


## v1.3.0 (2026-05-18)


## v1.2.0 (2026-05-18)

### Features

- Major updates
  ([`ebdf880`](https://github.com/anogowski/pytest-item-dict/commit/ebdf880d51163fe99149548fbc96ffad8e857c7a))

- Setup and teardown listed separately
  ([`e839d81`](https://github.com/anogowski/pytest-item-dict/commit/e839d811bbe46e9a0c1b5576e93b9635389b4d98))


## v1.1.2 (2024-11-13)


## v1.1.1 (2024-11-13)


## v1.1.0 (2024-11-12)


## v1.0.0 (2024-10-30)
