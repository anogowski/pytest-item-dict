"""Provide marked example tests.

Demonstrate collection of ``it`` and ``windows`` test cases.

Steps
-----
1. Define the example test class and its marked cases.
"""

import pytest


class Test_Windows:
	"""Group marked example test cases.

	Collect example cases marked ``it`` and ``windows``.

	Steps
	-----
	1. Expose the marked test methods to pytest.
	"""

	@pytest.mark.it
	@pytest.mark.windows
	def test_i_windows(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``it`` and ``windows`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass
