---
name: login-status
description: Check whether the user is logged into an OpenShift (OCP) cluster and which user and API server the session points at. Use when the user asks "am I logged in", "who am I on the cluster", "which cluster am I connected to", or before running other OCP checks.
---

# OCP login status

Uses the `ocp-mcp` MCP server. This skill is read-only.

## When to use
- The user asks whether they are logged in, or which user/cluster is active.
- Another OCP request fails with an authentication error. Check the session first.

## How
1. Call the `check_login` tool. It returns the current user and API server, or a "Not logged in" message.
2. Report the user and server. If not logged in, tell the user to run `oc login` in their own terminal.

## Rules
- Never ask the user to type a password or token into the chat.
- Do not attempt to log in on the user's behalf. Credentials stay in the user's terminal and `~/.kube/config`.
