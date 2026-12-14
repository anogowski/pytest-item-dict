"""Provide marked example tests.

Demonstrate collection of ``linux`` and ``vt`` test cases.

Steps
-----
1. Define the example test class and its marked cases.
"""

import pytest


class Test_Linux:
	"""Group marked example test cases.

	Collect example cases marked ``linux`` and ``vt``.

	Steps
	-----
	1. Expose the marked test methods to pytest.
	"""

	@pytest.mark.vt
	@pytest.mark.linux
	def test_v_linux(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``linux`` and ``vt`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass

	@pytest.mark.vt
	@pytest.mark.linux
	def test_v_linux_2(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``linux`` and ``vt`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass

	@pytest.mark.vt
	@pytest.mark.linux
	def test_v_linux_3(self) -> None:
		"""Provide an empty marked test case.

		Expose a passing example with ``linux`` and ``vt`` markers.

		Steps
		-----
		1. Complete the test without additional assertions.
		"""
		pass
