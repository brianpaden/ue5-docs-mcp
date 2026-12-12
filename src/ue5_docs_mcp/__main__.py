"""Allow ``python -m ue5_docs_mcp`` to run the ``ue5-docs`` CLI."""

import sys

from ue5_docs_mcp.cli import main

sys.exit(main())
