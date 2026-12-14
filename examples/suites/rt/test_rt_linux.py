"""Provide marked example tests.

Demonstrate collection of ``linux`` and ``rt`` test cases.

Steps
-----
1. Define the example test class and its marked cases.
"""

import pytest


class Test_RT_Linux:
	"""Group marked example test cases.

	Collect example cases marked ``linux`` and ``rt``.

	Steps
	-----
	1. Expose the marked test methods to pytest.
	"""

	@classmethod
	def setup_class(cls) -> None:
		"""Report the example setup phase.

		Print a message when pytest runs this setup hook.

		Steps
		-----
		1. Print the setup message.
		"""
		print("\n\n>>> Setup class: Test_RT_Linux")

	@classmethod
	def teardown_class(cls) -> None:
		"""Report the example teardown phase.

		Print a message when pytest runs this teardown hook.

		Steps
		-----
		1. Print the teardown message.
		"""
		print("\n>>> Teardown class: Test_RT_Linux")

	@pytest.mark.rt
	@pytest.mark.linux
	def test_rt_linux_1(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``linux`` and ``rt`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass

	@pytest.mark.rt
	@pytest.mark.linux
	def test_rt_linux_2(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``linux`` and ``rt`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass
