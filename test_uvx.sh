#!/bin/bash
cd /app/auto-mcp-upload
python3 scripts/fastmcp_local_tester.py --command "/usr/local/bin/uvx" --args "--from" "/app/auto-mcp-upload/data/1827/dist/iflow_mcp_narumiruna_mcpservertemplate-0.0.0-py3-none-any.whl" "mcpservertemplate"