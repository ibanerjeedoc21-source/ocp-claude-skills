---
name: cluster-health
description: Check OpenShift (OCP) cluster health. Shows nodes, pods in a namespace, cluster operators (oc get co) and the cluster version. Use when the user asks if the cluster is healthy, whether nodes are Ready, whether cluster operators are Available or Degraded, which OCP version is running, or for pod status in a namespace.
---

# OCP cluster health

Uses the `ocp-mcp` MCP server. All tools are read-only (`oc get`).

## Tools
- `get_nodes`: all nodes, roles, status and version.
- `get_cluster_operators`: Available / Progressing / Degraded for every cluster operator.
- `get_cluster_version`: current OCP version and update status.
- `get_pods(namespace)`: pods in one namespace. Ask for the namespace if the user did not give one.

## How
1. For "is the cluster healthy?", call `get_nodes` and `get_cluster_operators`, then summarise: node count and readiness, and any operator that is not Available=True, or is Progressing or Degraded.
2. For pod questions, call `get_pods` and point out pods not in Running or Completed state. Explain restart counts in context of pod age rather than flagging them blindly.
3. Present results as a short summary followed by a table when there are many rows.

## Rules
- Do not run commands that change the cluster.
- If a tool returns an error such as "oc not found" or "Unauthorized", stop and report it. Do not guess at results.
