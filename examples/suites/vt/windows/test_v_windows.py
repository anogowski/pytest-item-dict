"""Provide marked example tests.

Demonstrate collection of ``vt`` and ``windows`` test cases.

Steps
-----
1. Define the example test class and its marked cases.
"""

import pytest


class Test_Windows:
	"""Group marked example test cases.

	Collect example cases marked ``vt`` and ``windows``.

	Steps
	-----
	1. Expose the marked test methods to pytest.
	"""

	@pytest.mark.vt
	@pytest.mark.windows
	def test_v_windows_10(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``vt`` and ``windows`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass

	@pytest.mark.vt
	@pytest.mark.windows
	def test_v_windows_11(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``vt`` and ``windows`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass
