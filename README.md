# Real Shot Bot MCP Starter

This is a TEST-ONLY starter MCP server.

It intentionally contains NO proprietary Real Shot Bot prompts, frameworks, rules, or secret instructions.

## Files
- `server.py` — tiny MCP server with one `connection_test` tool
- `requirements.txt` — installs the official Python MCP package
- `.gitignore` — keeps common local secret files out of GitHub

## Render settings
- Runtime: Python
- Build Command: `pip install -r requirements.txt`
- Start Command: `python server.py`

Render will provide a public HTTPS URL such as:

`https://YOUR-SERVICE-NAME.onrender.com`

Your MCP URL will be:

`https://YOUR-SERVICE-NAME.onrender.com/mcp`

## IMPORTANT
Do not add your proprietary Real Shot Bot instructions yet.
First verify that ChatGPT can connect to this test server.
