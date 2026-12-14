#############################################
#	Dual License: BSD-3-Clause AND MPL-2.0	#
#	Copyright (c) 2024, Adam Nogowski		#
#############################################

"""Build and deploy the project documentation.

Run both MkDocs commands when this module is executed or imported.

Steps
-----
1. Build the documentation site.
2. Deploy the documentation with MkDocs.
"""

import os

os.system(command="mkdocs build")
os.system(command="mkdocs gh-deploy")
