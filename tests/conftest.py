#############################################
#	Dual License: BSD-3-Clause AND MPL-2.0	#
#	Copyright (c) 2024, Adam Nogowski		#
#############################################

"""Enable the pytester fixture for plugin tests.

Load pytest's isolated-project testing plugin.

Steps
-----
1. Register pytester with pytest.
"""

# Activate the pytester plugin so the `pytester` fixture is available in tests/
pytest_plugins = ["pytester"]
