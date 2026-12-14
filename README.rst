================
pytest-item-dict
================

.. image:: https://img.shields.io/pypi/v/pytest-item-dict.svg
    :target: https://pypi.org/project/pytest-item-dict
    :alt: PyPI version

.. image:: https://img.shields.io/pypi/pyversions/pytest-item-dict.svg
    :target: https://pypi.org/project/pytest-item-dict
    :alt: Python versions

.. image:: https://github.com/anogowski/pytest-item-dict/actions/workflows/publish-to-test-pypi.yml/badge.svg
    :target: https://github.com/anogowski/pytest-item-dict/actions/workflows/publish-to-test-pypi.yml
    :alt: See Build Status on GitHub Actions

Get a hierarchical dict of session.items
Used code from `pytest-collect-formatter`_

----

This `pytest`_ plugin was generated with `Cookiecutter`_ along with `@hackebrot`_'s `cookiecutter-pytest-plugin`_ template.


Features
--------

* Collection and test-result hierarchies keyed by pytest node IDs.
* Optional marker and duration tracking with aggregated outcome counts.


Requirements
------------

* Python 3.11 or newer.
* pytest 9.0.2 or newer, but below pytest 10.


Installation
------------

You can install "pytest-item-dict" via `pip`_ from `PyPI`_::

    $ pip install pytest-item-dict


Usage
-----

The plugin registers automatically. Access the collection and result
hierarchies from another pytest hook::

    def pytest_sessionfinish(session):
        plugin = session.config.pluginmanager.get_plugin("item_dict")
        if plugin is not None:
            print(plugin.collect_dict.hierarchy)
            print(plugin.test_dict.hierarchy)

Set ``create_item_dict = false`` in pytest configuration to disable it.
See the project documentation for all configuration options.

Contributing
------------
Install contributor dependencies with ``uv sync --group dev`` and run tests
with ``uv run pytest``. Run the compatibility matrix with ``uv run tox run``
and build the documentation with ``uv run mkdocs build --strict``.

License
-------
Dual License:

Distributed under the terms of both the `BSD-3`_ AND `Mozilla Public License 2.0`_ licenses.

"pytest-item-dict" is free and open source software


Issues
------

If you encounter any problems, please `file an issue`_ along with a detailed description.

.. _`Cookiecutter`: https://github.com/audreyr/cookiecutter
.. _`@hackebrot`: https://github.com/hackebrot
.. _`MIT`: https://opensource.org/licenses/MIT
.. _`BSD-3`: https://opensource.org/licenses/BSD-3-Clause
.. _`GNU GPL v3.0`: https://www.gnu.org/licenses/gpl-3.0.txt
.. _`Apache Software License 2.0`: https://www.apache.org/licenses/LICENSE-2.0
.. _`Mozilla Public License 2.0`: https://opensource.org/license/mpl-2-0
.. _`cookiecutter-pytest-plugin`: https://github.com/pytest-dev/cookiecutter-pytest-plugin
.. _`pytest-collect-formatter`: https://github.com/LaserPhaser/pytest-collect-formatter
.. _`file an issue`: https://github.com/anogowski/pytest-item-dict/issues
.. _`pytest`: https://github.com/pytest-dev/pytest
.. _`tox`: https://tox.readthedocs.io/en/latest/
.. _`pip`: https://pypi.org/project/pip/
.. _`PyPI`: https://pypi.org/project
