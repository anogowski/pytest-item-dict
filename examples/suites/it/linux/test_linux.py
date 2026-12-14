"""Provide marked example tests.

Demonstrate collection of ``it`` and ``linux`` test cases.

Steps
-----
1. Define the example test class and its marked cases.
"""

import pytest


class Test_Linux:
	"""Group marked example test cases.

	Collect example cases marked ``it`` and ``linux``.

	Steps
	-----
	1. Expose the marked test methods to pytest.
	"""

	@pytest.mark.it
	@pytest.mark.linux
	def test_i_linux(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``it`` and ``linux`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass
