#############################################
#	Dual License: BSD-3-Clause AND MPL-2.0	#
#	Copyright (c) 2024, Adam Nogowski		#
#############################################
"""Build test-run hierarchies with outcome and duration metrics.

This module provides :class:`TestDict`, a sub-class of
:class:`~pytest_item_dict.collect_dict.CollectionDict` that extends the
collection-time hierarchy with per-test outcomes, durations, and markers, then
*aggregates* those metrics upward through the hierarchy so that every parent
node (class, module, folder) exposes summarised counts and total duration.

Steps
-----
1. Import the collection hierarchy and metric definitions.
2. Define the test-run hierarchy builder.
"""

# Python Imports
from __future__ import annotations

from collections import defaultdict
from typing import Any, Final

# Pytest Imports
from pytest import Config, Item

# Plugin Imports
from pytest_item_dict.item_dict_enums import TestProperties, INIOptions, SETUP_TEARDOWN_KEYS
from pytest_item_dict.collect_dict import CollectionDict


class TestDict(CollectionDict):
	"""Extend collection hierarchies with test-run metrics.

	After a test session completes, calling :meth:`aggregate_counts` populates
	every non-leaf node with ``@counts`` (outcome breakdown) and, when
	durations are enabled, ``@total_duration`` (summed child durations in
	seconds).

	Steps
	-----
	1. Initialize the collection hierarchy and metric options.
	2. Record individual results and aggregate enabled metrics.

	Attributes
	----------
	UNEXECUTED : str
	    Sentinel outcome value (``"unexecuted"``) assigned to tests that were
	    collected but not yet executed.
	EXECUTED : str
	    Key used inside ``@counts`` for the number of tests that ran
	    (``total - unexecuted``).
	_set_outcomes : bool
	    Whether to record individual test outcomes in the hierarchy.
	_set_durations : bool
	    Whether to record individual and aggregated durations in the hierarchy.
	_update_on_test : bool
	    Whether to update the hierarchy dict after each individual test
	    (real-time) rather than only at session end.
	_set_hierarchy_outcomes : bool
	    Whether to aggregate outcome counts (``@counts``) at every non-leaf node.
	_set_hierarchy_durations : bool
	    Whether to aggregate total durations (``@total_duration``) at every
	    non-leaf node.
	"""

	__test__: bool = False  # Prevent pytest from collecting this class as a test case

	UNEXECUTED: Final[str] = "unexecuted"
	EXECUTED: Final[str] = "executed"

	def __init__(self, config: Config) -> None:
		"""Initialize test-run hierarchy options.

		Read marker, outcome, duration, and phase-reporting settings.

		Steps
		-----
		1. Initialize the collection hierarchy.
		2. Read the test-run reporting options.

		Parameters
		----------
		config
		    Active pytest configuration.
		"""
		super().__init__(config=config)
		self._add_markers: bool = bool(config.getini(name=INIOptions.SET_TEST_MARKERS))
		self._set_durations: bool = bool(config.getini(name=INIOptions.SET_TEST_DURATIONS))
		self._set_outcomes: bool = bool(config.getini(name=INIOptions.SET_TEST_OUTCOMES))
		self._update_on_test: bool = bool(config.getini(name=INIOptions.UPDATE_DICT_ON_TEST))
		self._set_hierarchy_outcomes: bool = bool(config.getini(name=INIOptions.SET_TEST_HIERARCHY_OUTCOMES))
		self._set_hierarchy_durations: bool = bool(config.getini(name=INIOptions.SET_TEST_HIERARCHY_DURATIONS))
		self._set_setup_teardown: bool = bool(config.getini(name=INIOptions.SET_SETUP_TEARDOWN))

	# ------------------------------------------------------------------
	# Properties
	# ------------------------------------------------------------------

	@property
	def set_outcomes(self) -> bool:
		"""Return whether individual outcomes are recorded.

		Expose the configured outcome-recording option.

		Steps
		-----
		1. Return the stored option.

		Returns
		-------
		result :
		    Value of the ``set_test_dict_outcomes`` ini option.
		"""
		return self._set_outcomes

	@property
	def set_durations(self) -> bool:
		"""Return whether individual durations are recorded.

		Expose the configured duration-recording option.

		Steps
		-----
		1. Return the stored option.

		Returns
		-------
		result :
		    Value of the ``set_test_dict_durations`` ini option.
		"""
		return self._set_durations

	@property
	def update_on_test(self) -> bool:
		"""Return whether results update after each test.

		Expose the configured per-test update option.

		Steps
		-----
		1. Return the stored option.

		Returns
		-------
		result :
		    Value of the ``update_dict_on_test`` ini option.
		"""
		return self._update_on_test

	@property
	def set_hierarchy_outcomes(self) -> bool:
		"""Return whether hierarchy outcomes are aggregated.

		Expose the configured hierarchy outcome option.

		Steps
		-----
		1. Return the stored option.

		Returns
		-------
		result :
		    Value of the ``set_test_hierarchy_dict_outcomes`` ini option.
		"""
		return self._set_hierarchy_outcomes

	@property
	def set_hierarchy_durations(self) -> bool:
		"""Return whether hierarchy durations are aggregated.

		Expose the configured hierarchy duration option.

		Steps
		-----
		1. Return the stored option.

		Returns
		-------
		result :
		    Value of the ``set_test_hierarchy_dict_durations`` ini option.
		"""
		return self._set_hierarchy_durations

	@property
	def set_setup_teardown(self) -> bool:
		"""Return whether setup and teardown outcomes are recorded.

		Expose the configured phase-reporting option.

		Steps
		-----
		1. Return the stored option.

		Returns
		-------
		result :
		    Value of the ``set_test_dict_setup_teardown`` ini option.
		"""
		return self._set_setup_teardown

	# ------------------------------------------------------------------
	# Outcome tracking
	# ------------------------------------------------------------------

	def set_unexecuted_test_outcomes(self) -> None:
		"""Initialise every item's ``@outcome`` attribute to ``"unexecuted"``.

		Called immediately after collection so that tests that are never
		reached (e.g. due to a session-abort) retain a meaningful outcome
		rather than being absent from the hierarchy.

		Steps
		-----
		1. Set each item's outcome to ``unexecuted``.
		2. Write each initial outcome to the hierarchy.
		"""
		if self._set_outcomes:
			for item in self.items:
				setattr(item, TestProperties.OUTCOME, self.UNEXECUTED)
				self.set_outcome_attribute(item=item)

	def set_test_outcomes(self) -> None:
		"""Write each item's current ``outcome`` attribute into the hierarchy.

		Iterates over all items and calls :meth:`set_outcome_attribute` for
		each.  Useful for a final one-shot sync at session end.

		Steps
		-----
		1. Write the current outcome for each collected item.
		"""
		if self._set_outcomes:
			for item in self.items:
				self.set_outcome_attribute(item=item)

	def set_outcome_attribute(self, item: Item) -> None:
		"""Write *item*'s ``outcome`` attribute into the test-dict hierarchy.

		Persist the outcome when reporting is enabled and the item has one.

		Steps
		-----
		1. Check the reporting option and item attribute.
		2. Write the outcome at the item path.

		Parameters
		----------
		item
		    The test item whose outcome to persist.
		"""
		if self._set_outcomes and hasattr(item, TestProperties.OUTCOME):
			key_path: list[str] = self.get_key_path(path=item.nodeid)
			self.set_attribute(
			    key_path=key_path,
			    key=TestProperties.OUTCOME,
			    value=getattr(item, TestProperties.OUTCOME),
			)

	# ------------------------------------------------------------------
	# Duration tracking
	# ------------------------------------------------------------------

	def set_duration_attribute(self, item: Item) -> None:
		"""Write *item*'s accumulated duration (seconds) into the hierarchy.

		The duration is stored as a plain :class:`float` (seconds) to
		facilitate numeric aggregation in :meth:`aggregate_counts`.

		Steps
		-----
		1. Check the reporting option and item attribute.
		2. Convert the duration to seconds and write it at the item path.

		Parameters
		----------
		item
		    The test item whose ``duration`` attribute to persist.
		"""
		if self._set_durations and hasattr(item, TestProperties.DURATION):
			key_path: list[str] = self.get_key_path(path=item.nodeid)
			duration_seconds: float = float(getattr(item, TestProperties.DURATION))
			self.set_attribute(
			    key_path=key_path,
			    key=TestProperties.DURATION,
			    value=duration_seconds,
			)

	# ------------------------------------------------------------------
	# Setup / teardown tracking
	# ------------------------------------------------------------------

	def set_setup_attribute(self, item: Item) -> None:
		"""Write *item*'s setup-phase outcome into the hierarchy.

		Stored as a child node of the test node under the key
		``setup_method`` (class-based tests) or ``setup_function``
		(module-level functions).  The child dict contains a single
		``@outcome`` attribute.  Because the key is listed in
		:data:`~pytest_item_dict.item_dict_enums.SETUP_TEARDOWN_KEYS` it is
		never counted by :meth:`_aggregate_node`.

		Steps
		-----
		1. Check the reporting option and item attribute.
		2. Write the outcome under the appropriate setup node.

		Parameters
		----------
		item
		    The test item whose ``setup_outcome`` attribute to persist.
		"""
		if not self._set_setup_teardown or not hasattr(item, TestProperties.SETUP_OUTCOME):
			return
		key_path: list[str] = self.get_key_path(path=item.nodeid)
		setup_key: str = "setup_method" if getattr(item, "cls", None) is not None else "setup_function"
		self._set_new_value(
		    key_path=key_path + [setup_key, f"@{TestProperties.OUTCOME}"],
		    value=getattr(item, TestProperties.SETUP_OUTCOME),
		)

	def set_teardown_attribute(self, item: Item) -> None:
		"""Write *item*'s teardown-phase outcome into the hierarchy.

		Stored as a child node of the test node under the key
		``teardown_method`` (class-based tests) or ``teardown_function``
		(module-level functions).  Because the key is listed in
		:data:`~pytest_item_dict.item_dict_enums.SETUP_TEARDOWN_KEYS` it is
		never counted by :meth:`_aggregate_node`.

		Steps
		-----
		1. Check the reporting option and item attribute.
		2. Write the outcome under the appropriate teardown node.

		Parameters
		----------
		item
		    The test item whose ``teardown_outcome`` attribute to persist.
		"""
		if not self._set_setup_teardown or not hasattr(item, TestProperties.TEARDOWN_OUTCOME):
			return
		key_path: list[str] = self.get_key_path(path=item.nodeid)
		teardown_key: str = "teardown_method" if getattr(item, "cls", None) is not None else "teardown_function"
		self._set_new_value(
		    key_path=key_path + [teardown_key, f"@{TestProperties.OUTCOME}"],
		    value=getattr(item, TestProperties.TEARDOWN_OUTCOME),
		)

	def set_class_setup_attribute(self, item: Item) -> None:
		"""Write the ``setup_class`` outcome to the parent class node.

		Called for the first test item in a class when that class defines
		``setup_class``.  The outcome recorded is the setup-phase result of
		that first item (which includes the ``setup_class`` call).  Stored
		under the key ``setup_class`` at the class-level hierarchy node so
		that it appears as a sibling to the test methods.

		Steps
		-----
		1. Check the reporting option, outcome, and class.
		2. Write the outcome at the parent class node.

		Parameters
		----------
		item
		    The first test item in the class.
		"""
		if not self._set_setup_teardown or not hasattr(item, TestProperties.SETUP_OUTCOME) or getattr(item, "cls", None) is None:
			return
		key_path: list[str] = self.get_key_path(path=item.nodeid)
		class_path: list[str] = key_path[:-1]  # strip the test function name
		self._set_new_value(
		    key_path=class_path + ["setup_class", f"@{TestProperties.OUTCOME}"],
		    value=getattr(item, TestProperties.SETUP_OUTCOME),
		)

	def set_class_teardown_attribute(self, item: Item) -> None:
		"""Write the ``teardown_class`` outcome to the parent class node.

		Called for the last test item in a class when that class defines
		``teardown_class``.  The outcome recorded is the teardown-phase
		result of that last item (which includes the ``teardown_class``
		call).  Stored under the key ``teardown_class`` at the class-level
		hierarchy node.

		Steps
		-----
		1. Check the reporting option, outcome, and class.
		2. Write the outcome at the parent class node.

		Parameters
		----------
		item
		    The last test item in the class.
		"""
		if not self._set_setup_teardown or not hasattr(item, TestProperties.TEARDOWN_OUTCOME) or getattr(item, "cls", None) is None:
			return
		key_path: list[str] = self.get_key_path(path=item.nodeid)
		class_path: list[str] = key_path[:-1]  # strip the test function name
		self._set_new_value(
		    key_path=class_path + ["teardown_class", f"@{TestProperties.OUTCOME}"],
		    value=getattr(item, TestProperties.TEARDOWN_OUTCOME),
		)

	# ------------------------------------------------------------------
	# Aggregation
	# ------------------------------------------------------------------

	def aggregate_counts(self) -> None:
		"""Recursively aggregate outcome counts and durations through the hierarchy.

		For each non-leaf node, compute outcome counts and duration totals.
		Store ``@counts`` when ``set_test_hierarchy_dict_outcomes`` is enabled
		and ``@total_duration`` when ``set_test_hierarchy_dict_durations`` is
		enabled.

		Leaf nodes are detected structurally: a node is a leaf when it contains
		no child keys whose values are plain dicts (``@``-prefixed attribute
		keys are ignored).

		Steps
		-----
		1. Recursively aggregate the root hierarchy node.

		Notes
		-----
		The method mutates ``_hierarchy`` in place and is idempotent.  It
		should be called once, after all individual outcomes and durations have
		been recorded (i.e. from ``pytest_sessionfinish``).

		Examples
		--------
		Given a two-test module hierarchy with outcome aggregation enabled::

		    {
		        "test_mod.py": {
		            "test_pass": {"@outcome": "passed"},
		            "test_fail": {"@outcome": "failed"},
		        }
		    }

		After ``aggregate_counts()``::

		    {
		        "@counts": {"passed": 1, "failed": 1, "skipped": 0,
		                    "unexecuted": 0, "total": 2, "executed": 2},
		        "test_mod.py": {
		            "@counts": {"passed": 1, "failed": 1, "skipped": 0,
		                        "unexecuted": 0, "total": 2, "executed": 2},
		            "test_pass": {"@outcome": "passed"},
		            "test_fail": {"@outcome": "failed"},
		        }
		    }
		"""
		self._aggregate_node(self._hierarchy)

	def _aggregate_node(
	    self,
	    node: dict[str, Any],
	) -> tuple[dict[str, int], float]:
		"""Recursively aggregate a single hierarchy node.

		Count descendant outcomes and sum their durations.

		Steps
		-----
		1. Identify test leaves and exclude setup and teardown nodes.
		2. Aggregate child counts and durations.
		3. Store enabled parent metrics and return the totals.

		Parameters
		----------
		node
		    A node from the test-dict hierarchy.  Attribute keys are prefixed
		    with ``"@"``; child nodes are plain keys whose values are ``dict``
		    instances.

		Returns
		-------
		result :
		    Outcome counts and the sum of descendant durations in seconds.
		    Parent counts include ``"total"`` and ``"executed"``; a leaf
		    returns its outcome and a total of one.
		"""
		outcome_key: str = f"@{TestProperties.OUTCOME}"
		duration_key: str = f"@{TestProperties.DURATION}"

		# Structural leaf detection: no non-attribute dict children.
		child_keys: list[str] = [k for k, v in node.items() if not k.startswith("@") and isinstance(v, dict) and k not in SETUP_TEARDOWN_KEYS]

		# Note 6: Even an empty node is treated as a single test leaf
		if not child_keys:
			# ── Leaf node ──────────────────────────────────────────────
			outcome: str = node.get(outcome_key, self.UNEXECUTED)
			duration: float = float(node.get(duration_key, 0.0))
			return {outcome: 1, "total": 1}, duration

		# ── Parent node: aggregate children ────────────────────────────
		counts: defaultdict[str, int] = defaultdict(int)
		total_duration: float = 0.0

		# Note 7: Totals propagate even when parent-node storage is disabled
		for key in child_keys:
			child_counts, child_duration = self._aggregate_node(node[key])
			for label, count in child_counts.items():
				counts[label] += count
			total_duration += child_duration

		# Guarantee all standard outcome keys are present even when zero.
		for outcome in ("passed", "failed", "skipped", self.UNEXECUTED):
			counts.setdefault(outcome, 0)
		counts[self.EXECUTED] = counts["total"] - counts[self.UNEXECUTED]

		if self._set_hierarchy_outcomes:
			node[f"@{TestProperties.COUNTS}"] = dict(counts)
		# Note 8: Recording individual durations uses a separate configuration option
		if self._set_hierarchy_durations:
			node[f"@{TestProperties.TOTAL_DURATION}"] = total_duration

		return dict(counts), total_duration

	# ------------------------------------------------------------------
	# Session-end runners
	# ------------------------------------------------------------------

	def run_ini_options(self) -> None:
		"""Execute all ini-option-driven metric recording for the test run.

		Iterates over :attr:`items` and calls :meth:`set_marker_attribute`
		and :meth:`set_duration_attribute` for each item when the respective
		ini options are enabled.

		Steps
		-----
		1. Visit collected items when either option is enabled.
		2. Write each enabled item property.
		"""
		if self._add_markers or self._set_durations:
			for item in self.items:
				self.set_marker_attribute(item=item)
				self.set_duration_attribute(item=item)

	def run_setup_teardown(
	    self,
	    class_first_items: frozenset[Item],
	    class_last_items: frozenset[Item],
	) -> None:
		"""Write all setup/teardown outcomes into the hierarchy at session end.

		For every collected item the per-test setup and teardown outcomes are
		written (``setup_method`` / ``teardown_method`` for class-based tests,
		``setup_function`` / ``teardown_function`` for module-level tests).
		For the first item in each class that defines ``setup_class``, the
		class-level ``setup_class`` outcome is written at the class node.
		Similarly for ``teardown_class`` at the last item.

		When setup/teardown reporting is enabled, this method is called at
		session end regardless of the ``update_dict_on_test`` setting.

		Steps
		-----
		1. Write setup and teardown outcomes for collected items.
		2. Write applicable class-level outcomes for boundary items.

		Parameters
		----------
		class_first_items
		    The first collected item in each test class.
		class_last_items
		    The last collected item in each test class.
		"""
		if not self._set_setup_teardown:
			return
		for item in self.items:
			self.set_setup_attribute(item=item)
			self.set_teardown_attribute(item=item)
		for item in class_first_items:
			item_cls = getattr(item, "cls", None)
			if item_cls is not None and hasattr(item_cls, "setup_class"):
				self.set_class_setup_attribute(item=item)
		for item in class_last_items:
			item_cls = getattr(item, "cls", None)
			if item_cls is not None and hasattr(item_cls, "teardown_class"):
				self.set_class_teardown_attribute(item=item)
