# openshift-ocp: OpenShift health checks for Claude

Read-only OpenShift (OCP) cluster checks through a FastMCP server and two skills.
Tested on OCP 4.18 / RHEL 9 / Python 3.12 / Claude Code.

## What it does

Ask in plain English: "Am I logged into OCP?", "Are all cluster operators healthy?",
"Show pods in openshift-monitoring", "What OCP version is running?"

| Skill | Tools |
|---|---|
| login-status | `check_login` |
| cluster-health | `get_nodes`, `get_cluster_operators`, `get_cluster_version`, `get_pods` |

Also exposes 2 MCP prompts and 2 MCP resources. Every tool only runs `oc get` / `oc whoami`.
The server never handles credentials. Log in yourself with `oc login`.

## Requirements

- `oc` CLI in PATH and an active `oc login` session
- Python 3.10+ with `pip install fastmcp` (RHEL 9 default python3 is 3.9: install python3.12
  and change `"command"` in `.mcp.json` to `python3.12`)

## Install (Claude Code)

Run these two commands inside Claude Code:

    /plugin marketplace add ibanerjeedoc21-source/ocp-claude-skills
    /plugin install openshift-ocp@ocp-claude-skills

Then run `/mcp` and confirm `ocp-mcp` shows connected.

## Not included

Nginx deployment and an in-chat login tool were removed: the first is untested and the
second would pass passwords through the chat.

## License

Apache 2.0
