#############################################
#	Dual License: BSD-3-Clause AND MPL-2.0	#
#	Copyright (c) 2024, Adam Nogowski		#
#############################################
"""Provide the pytest-item-dict plugin entry point.

This module registers :class:`ItemDictPlugin` with pytest's plugin manager,
wires up the relevant hooks, and exposes two public objects:

* ``plugin.collect_dict`` — a :class:`~pytest_item_dict.collect_dict.CollectionDict`
  populated after the collection phase.
* ``plugin.test_dict`` — a :class:`~pytest_item_dict.test_dict.TestDict`
  populated incrementally during the run and finalised (with aggregated
  counts) at session end.

Module-level helpers :func:`write_json_file` and :func:`write_xml_file`
can serialise either hierarchy to disk on demand.

Steps
-----
1. Register pytest options and the plugin.
2. Collect item hierarchies and update test results.

Attributes
----------
ITEM_DICT_PLUGIN_NAME : str
    Canonical name used to register and look up the plugin instance.
"""

from __future__ import annotations

from typing import Any, Final, Generator
import json
from pathlib import Path
from copy import deepcopy
import time

# Pip Includes
from data_to_xml.xml_converter import XMLConverter

# PyTest Includes
from pluggy import PluginManager
import pytest
from pytest import Item, Session, Config, Parser, CallInfo, TestReport

# Plugin Includes
from pytest_item_dict.item_dict_enums import INIOptions, CollectTypes, TestProperties
from pytest_item_dict.collect_dict import CollectionDict
from pytest_item_dict.test_dict import TestDict

ITEM_DICT_PLUGIN_NAME: Final[str] = "item_dict"
"""str : Canonical name used to register and look up the plugin instance."""

# def pytest_addhooks(pluginmanager: PluginManager) -> None:
# 	"""Register Pytest hooks

# 	Args:
# 		pluginmanager (PluginManager): pluggy.PluginManager
# 	"""
# 	from pytest_item_dict import hooks

# 	pluginmanager.add_hookspecs(hooks)


def pytest_addoption(parser: Parser) -> None:
	"""Register pytest ini options for the plugin.

	Register the plugin's pytest ini settings and defaults.

	Steps
	-----
	1. Register the item-dict configuration options.

	Parameters
	----------
	parser
	    The pytest option parser.
	"""
	group: pytest.OptionGroup = parser.getgroup(name=ITEM_DICT_PLUGIN_NAME)
	parser.addini(name=INIOptions.CREATE_ITEM_DICT, type='bool', default=True, help='create collection and test hierarchical dicts')
	parser.addini(name=INIOptions.SET_COLLECT_MARKERS, type='bool', default=False, help='set test markers in collection hierarchical dict')
	parser.addini(name=INIOptions.SET_TEST_MARKERS, type='bool', default=False, help='set test markers in test hierarchical dict')
	parser.addini(name=INIOptions.SET_TEST_OUTCOMES, type='bool', default=True, help='set test outcomes in test hierarchical dict')
	parser.addini(name=INIOptions.UPDATE_DICT_ON_TEST, type='bool', default=True, help='update the test outcomes after each test in test hierarchical dict')
	parser.addini(name=INIOptions.SET_TEST_DURATIONS, type='bool', default=False, help='set test durations in test hierarchical dict')
	parser.addini(name=INIOptions.SET_TEST_HIERARCHY_OUTCOMES, type='bool', default=False, help='count test outcomes in test hierarchical dict')
	parser.addini(name=INIOptions.SET_TEST_HIERARCHY_DURATIONS, type='bool', default=False, help='calculate test durations in test hierarchical dict')
	parser.addini(name=INIOptions.SET_SETUP_TEARDOWN, type='bool', default=False, help='record setup/teardown phase outcomes in test hierarchical dict')


def pytest_configure(config: Config) -> None:
	"""Register :class:`ItemDictPlugin` with pytest's plugin manager.

	Register the plugin only when its master option is enabled.

	Steps
	-----
	1. Read the plugin enablement option.
	2. Create and register the plugin when enabled.

	Parameters
	----------
	config
	    The active pytest configuration object.
	"""
	create_item_dict: bool = bool(config.getini(name=INIOptions.CREATE_ITEM_DICT))
	if create_item_dict:
		item_dict_plugin: ItemDictPlugin = ItemDictPlugin(config=config)
		config.pluginmanager.register(plugin=item_dict_plugin, name=ITEM_DICT_PLUGIN_NAME)


def pytest_unconfigure(config: Config) -> None:
	"""Unregister :class:`ItemDictPlugin` from pytest's plugin manager.

	Remove the plugin if it was registered.

	Steps
	-----
	1. Look up the plugin by name.
	2. Unregister it when present.

	Parameters
	----------
	config
	    The active pytest configuration object.
	"""
	item_dict_plugin: object | None = config.pluginmanager.getplugin(name=ITEM_DICT_PLUGIN_NAME)
	if item_dict_plugin is not None:
		config.pluginmanager.unregister(plugin=item_dict_plugin)


def write_json_file(
    hierarchy: dict[str, Any],
    prefix: str = "collect",
    name: str = "hierarchy",
) -> None:
	"""Serialise a hierarchy dict to a JSON file under ``output/reports/``.

	Create the report directory and write the hierarchy as JSON.

	Steps
	-----
	1. Build the output path and create its parent directory.
	2. Serialize and write the hierarchy.

	Parameters
	----------
	hierarchy
	    The hierarchical dict to serialise.
	prefix
	    File-name prefix (default ``"collect"``).
	name
	    File-name stem (default ``"hierarchy"``).
	"""
	output_file: str = Path(f"{__file__}/../../../output/reports/{prefix}_{name}.json").as_posix()
	Path(output_file).parent.mkdir(mode=0o764, parents=True, exist_ok=True)
	with open(file=output_file, mode="w+") as f:
		f.write(json.dumps(obj=hierarchy) + "\n")


def write_xml_file(
    hierarchy: dict[str, Any],
    prefix: str = "collect",
    name: str = "hierarchy",
) -> None:
	"""Serialise a hierarchy dict to an XML file under ``output/reports/``.

	Convert the hierarchy to XML and write a report file.

	Steps
	-----
	1. Convert the hierarchy with a ``pytest`` root.
	2. Create the report directory and write the XML.

	Parameters
	----------
	hierarchy
	    The hierarchical dict to serialise.
	prefix
	    File-name prefix (default ``"collect"``).
	name
	    File-name stem (default ``"hierarchy"``).
	"""
	output_file: str = Path(f"{__file__}/../../../output/reports/{prefix}_{name}.xml").as_posix()
	xml: XMLConverter = XMLConverter(my_dict=hierarchy, root_node="pytest")
	Path(output_file).parent.mkdir(mode=0o764, parents=True, exist_ok=True)
	with open(file=output_file, mode="w+") as f:
		f.writelines(xml.formatted_xml)


class ItemDictPlugin:
	"""Manage the pytest item hierarchy dictionaries.

	Two hierarchy dicts are managed throughout the session:

	* :attr:`collect_dict` — populated once during collection and optionally
	  annotated with markers.
	* :attr:`test_dict` — a deep copy of the collection dict, updated
	  incrementally with outcomes/durations as each test runs, then finalised
	  (with aggregated counts) in ``pytest_sessionfinish``.

	Steps
	-----
	1. Initialize the collection and test dictionaries.
	2. Build hierarchies during collection and record results during the run.

	Attributes
	----------
	config : pytest.Config
	    Stored reference to the pytest ``Config`` object.
	collect_dict : CollectionDict
	    Hierarchy built from collected items.
	test_dict : TestDict
	    Hierarchy extended with outcomes, durations, markers, and aggregated
	    counts.
	_suite_start_time : float
	    Wall-clock timestamp captured at plugin instantiation, used to compute
	    total suite duration.
	"""

	def __init__(self, config: Config) -> None:
		"""Initialize plugin state.

		Create independent collection and test hierarchies for the session.

		Steps
		-----
		1. Store the pytest configuration.
		2. Initialize the dictionaries, start time, and class boundary sets.

		Parameters
		----------
		config
		    Active pytest configuration.
		"""
		self.config: Config = config
		self.collect_dict: CollectionDict = CollectionDict(config=config)
		self.test_dict: TestDict = TestDict(config=config)
		self._suite_start_time: float = time.time()
		self._class_first_items: frozenset[Item] = frozenset()
		self._class_last_items: frozenset[Item] = frozenset()

	def pytest_collection_modifyitems(
	    self,
	    session: Session,
	    config: Config,
	    items: list[Item],
	) -> None:
		"""Build both hierarchy dicts immediately after collection.

		Initialize item metrics and both hierarchy dictionaries.

		Steps
		-----
		1. Initialize each item's duration and outcome.
		2. Build and copy the collection hierarchy.
		3. Record markers, initial outcomes, and class boundaries when enabled.

		Parameters
		----------
		session
		    The pytest session object.
		config
		    The pytest config object.
		items
		    Ordered list of collected test items (may be filtered in place).
		"""
		for item in items:
			setattr(item, TestProperties.DURATION, 0.0)
			setattr(item, TestProperties.OUTCOME, "unexecuted")
		self.collect_dict.create_hierarchy_dict(items=items)

		# Note 8: A deep copy keeps runtime updates out of the collection snapshot
		self.test_dict.hierarchy = deepcopy(self.collect_dict.hierarchy)
		self.test_dict.items = items

		self.collect_dict.run_ini_options()
		self.test_dict.set_unexecuted_test_outcomes()

		if self.test_dict.set_setup_teardown:
			# Note 9: Class setup and teardown are reported through boundary items
			class_first: dict[type, Item] = {}
			class_last: dict[type, Item] = {}
			for item in items:
				item_cls = getattr(item, "cls", None)
				if item_cls is not None:
					if item_cls not in class_first:
						class_first[item_cls] = item
					class_last[item_cls] = item
			self._class_first_items = frozenset(class_first.values())
			self._class_last_items = frozenset(class_last.values())

	def pytest_collection_finish(self, session: Session) -> dict[Any, Any]:
		"""Return the collection hierarchy after all modifications are applied.

		Record collection duration and count the collected tests.

		Steps
		-----
		1. Record elapsed time and count hierarchy leaves.
		2. Return the collection hierarchy.

		Parameters
		----------
		session
		    The pytest session object.

		Returns
		-------
		result :
		    The root of the collection hierarchy dict.
		"""
		self.collect_dict._total_duration = time.time() - self._suite_start_time
		self.collect_dict.count_tests()
		# write_json_file(hierarchy=self.collect_dict.hierarchy)
		# write_xml_file(hierarchy=self.collect_dict.hierarchy)
		return self.collect_dict.hierarchy

	def pytest_sessionfinish(self, session: Session) -> None:
		"""Finalise the test-run hierarchy and compute aggregated metrics.

		Called after all tests have completed.  Writes per-item durations and
		markers (if enabled), then runs :meth:`~TestDict.aggregate_counts` to
		bubble outcome counts and total durations up through every parent node.

		Steps
		-----
		1. Record elapsed time and enabled item properties.
		2. Record phase results and aggregate metrics when enabled.

		Parameters
		----------
		session
		    The pytest session object.
		"""
		self.test_dict._total_duration = time.time() - self._suite_start_time
		self.test_dict.run_ini_options()
		if self.test_dict.set_setup_teardown:
			self.test_dict.run_setup_teardown(
			    class_first_items=self._class_first_items,
			    class_last_items=self._class_last_items,
			)
		if self.test_dict.set_hierarchy_outcomes or self.test_dict.set_hierarchy_durations:
			self.test_dict.aggregate_counts()

	@pytest.hookimpl(tryfirst=True, hookwrapper=True)
	def pytest_runtest_makereport(
	    self,
	    item: Item,
	    call: CallInfo,
	) -> Generator[None, Any, None]:
		"""Capture per-test outcomes and cumulative durations in real time.

		This hook wraps the default report-creation mechanism so it can inspect
		the :class:`~pytest.TestReport` for each test phase.  Only the
		``"call"`` phase updates the test outcome; all phases contribute to the
		cumulative item duration.

		Steps
		-----
		1. Yield to pytest's report hook.
		2. Accumulate duration and update enabled outcomes for the reported phase.

		Parameters
		----------
		item
		    The test item being reported.
		call
		    Timing and exception information for the current test phase.

		Yields
		------
		None
		    Delegation point; the wrapped hook produces the
		    :class:`~pytest.TestReport`.
		"""
		# Note 10: Yield lets pytest create the report before this wrapper reads it
		outcome = yield
		report: TestReport = outcome.get_result()

		if hasattr(item, TestProperties.DURATION):
			# Note 11: Each phase contributes to the same per-item duration
			prev_duration: float = getattr(item, TestProperties.DURATION)
			setattr(item, TestProperties.DURATION, prev_duration + report.duration)

		match report.when:

			case "call":
				if self.test_dict.set_outcomes:
					setattr(item, TestProperties.OUTCOME, report.outcome)
					if self.test_dict.update_on_test:
						self.test_dict.set_outcome_attribute(item=item)

			case "setup":
				if self.test_dict.set_setup_teardown:
					setattr(item, TestProperties.SETUP_OUTCOME, report.outcome)
					if self.test_dict.update_on_test:
						self.test_dict.set_setup_attribute(item=item)
						item_cls = getattr(item, "cls", None)
						if (item in self._class_first_items and item_cls is not None and hasattr(item_cls, "setup_class")):
							self.test_dict.set_class_setup_attribute(item=item)

			case "teardown":
				if self.test_dict.set_setup_teardown:
					setattr(item, TestProperties.TEARDOWN_OUTCOME, report.outcome)
					if self.test_dict.update_on_test:
						self.test_dict.set_teardown_attribute(item=item)
						item_cls = getattr(item, "cls", None)
						if (item in self._class_last_items and item_cls is not None and hasattr(item_cls, "teardown_class")):
							self.test_dict.set_class_teardown_attribute(item=item)

			case _:
				pass
