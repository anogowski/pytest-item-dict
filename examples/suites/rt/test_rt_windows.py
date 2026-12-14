"""Provide marked example tests.

Demonstrate collection of ``rt`` and ``windows`` test cases.

Steps
-----
1. Define the example test class and its marked cases.
"""

import pytest


class Test_RT_Windows:
	"""Group marked example test cases.

	Collect example cases marked ``rt`` and ``windows``.

	Steps
	-----
	1. Expose the marked test methods to pytest.
	"""

	def setup_method(self) -> None:
		"""Report the example setup phase.

		Print a message when pytest runs this setup hook.

		Steps
		-----
		1. Print the setup message.
		"""
		print("\n\n>>> Setup method")

	def teardown_method(self) -> None:
		"""Report the example teardown phase.

		Print a message when pytest runs this teardown hook.

		Steps
		-----
		1. Print the teardown message.
		"""
		print("\n>>> Teardown method")

	@pytest.mark.rt
	@pytest.mark.windows
	def test_rt_windows_1(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``rt`` and ``windows`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass

	@pytest.mark.rt
	@pytest.mark.windows
	def test_rt_windows_2(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``rt`` and ``windows`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass
