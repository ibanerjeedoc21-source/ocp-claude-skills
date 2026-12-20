# OCP Claude Skills

> **OpenShift cluster health checks for Claude** — a FastMCP server plus Claude skills, packaged as a Claude Code plugin.

[![FastMCP](https://img.shields.io/badge/FastMCP-3.2.4-blue)](https://gofastmcp.com)
[![OCP](https://img.shields.io/badge/OpenShift-4.18-red)](https://www.redhat.com/en/technologies/cloud-computing/openshift)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Plugin-green)](https://code.claude.com)
[![License](https://img.shields.io/badge/License-Apache%202.0-yellow)](LICENSE)

---

## What It Does

Natural language OpenShift cluster checks through Claude Code.
Just describe what you want — Claude calls the right tool automatically.

```
"Am I logged into OCP?"
"Show me all nodes"
"Are all cluster operators healthy?"
"Show pods in namespace openshift-monitoring"
"What OCP version is running?"
```

Every tool is **read-only** (`oc get`, `oc whoami`). The server never handles credentials — you log in with `oc login` in your own terminal and the server uses your existing kubeconfig.

---

## Architecture

```
You (natural language)
        ↓
Claude reads the skill (SKILL.md) → knows WHEN to act
        ↓
Claude calls an MCP tool via .mcp.json → typed, enforced interface
        ↓
FastMCP server (ocp_mcp_server.py) runs the oc command
        ↓
Result returned and analysed by Claude
```

| Layer | File | Role |
|---|---|---|
| Skill | `skills/*/SKILL.md` | Tells Claude when and how to use the tools |
| Server | `ocp_mcp_server.py` | FastMCP server that executes `oc` commands |
| Config | `.mcp.json` | Tells Claude Code how to start the server (STDIO) |
| Plugin | `.claude-plugin/` | Makes the repo installable as a Claude Code plugin |

---

## Skills & Tools

| Skill | Tool | Description |
|---|---|---|
| login-status | `check_login` | Show current user and API server |
| cluster-health | `get_nodes` | All nodes with roles, status and version |
| cluster-health | `get_cluster_operators` | Available / Progressing / Degraded for every operator |
| cluster-health | `get_cluster_version` | Current OCP version and update status |
| cluster-health | `get_pods` | Pods and status in a namespace |

**MCP primitives:** 5 tools, 2 prompts (`login_status_prompt`, `pod_health_prompt`), 2 resources (`ocp://login-status`, `ocp://cluster-overview`).

---

## Requirements

- Claude Code
- `oc` CLI in PATH and an active `oc login` session
- Python 3.10+ with `pip install fastmcp`
- On RHEL 9 the default `python3` is 3.9. Install `python3.12` and change `"command"` in `.mcp.json` to `python3.12`

---

## Installation

### As a Claude Code plugin

Run these inside Claude Code:

```
/plugin marketplace add ibanerjeedoc21-source/ocp-claude-skills
/plugin install openshift-ocp@ocp-claude-skills
```

### Manual

```bash
git clone https://github.com/ibanerjeedoc21-source/ocp-claude-skills
cd ocp-claude-skills
python3.12 -m pip install fastmcp
python3.12 -c "import fastmcp; print('fastmcp OK')"
oc whoami
claude --plugin-dir .
```

---

## Verify MCP Connected

Inside Claude Code:

```
/mcp
```

Expected: `ocp-mcp` shows as connected. The first time each tool runs, Claude Code asks for approval. Choose *"Yes, and don't ask again"* for tools you trust.

---

## Demo Output

### Nodes

```
6 nodes — 3 masters + 3 workers — all Ready

vmocp-master1   control-plane   v1.31.11
vmocp-master2   control-plane   v1.31.11
vmocp-master3   control-plane   v1.31.11
vmocp-worker1   worker          v1.31.11
vmocp-worker2   worker          v1.31.11
vmocp-worker3   worker          v1.31.11
```

### Pods (openshift-monitoring)

```
23 pods — all Running

alertmanager-main-0           6/6   Running
alertmanager-main-1           6/6   Running
cluster-monitoring-operator   1/1   Running
kube-state-metrics            3/3   Running
prometheus-k8s-0              6/6   Running
prometheus-k8s-1              6/6   Running
thanos-querier                6/6   Running
... (23 total)
```

Live screenshots are in [`demo-screenshot/`](demo-screenshot/).

---

## Project Structure

```
ocp-claude-skills/
├── .claude-plugin/
│   ├── plugin.json              ← plugin manifest
│   └── marketplace.json         ← lets users install straight from this repo
├── .mcp.json                    ← MCP client config (starts the server)
├── ocp_mcp_server.py            ← FastMCP server (all tools)
├── requirements.txt             ← fastmcp
├── demo-screenshot/             ← live test screenshots
└── skills/
    ├── login-status/SKILL.md
    └── cluster-health/SKILL.md
```

---

## Tested On

| Component | Version |
|---|---|
| OpenShift | 4.18 |
| Kubernetes | v1.31.11 |
| FastMCP | 3.2.4 |
| Python | 3.12 |
| OS | RHEL 9 |
| Claude Code | v2.1.112 |

---

## Roadmap

- [ ] `oc describe pod` for deep pod inspection
- [ ] `oc get events` for cluster event analysis
- [ ] OpenShift AI (RHOAI) namespace monitoring
- [ ] HTTP/SSE transport for remote use
- [ ] Optional, opt-in deployment skills

---

## Contributing

Issues and PRs are welcome. To add a tool, follow the pattern in `ocp_mcp_server.py` (`run_oc(...)` helper, typed arguments, docstring) and describe it in the relevant `SKILL.md`. Keep tools read-only unless clearly documented otherwise.

---

## Author

**Indranil Banerjee**
Senior Technical Consultant @ HPE | ex-TCS | ex-Wipro
OpenShift • DevOps • Multi-Cloud | Building with RAG, Agentic AI & Claude
NVIDIA + Azure AI Certified | RHCS OpenShift Admin
18+ years Unix/Linux/DevOps/OCP infrastructure
📍 Kolkata, West Bengal, India

[LinkedIn](https://www.linkedin.com/in/indranil-banerjee-894a5016) · [Medium](https://i-banerjee83.medium.com)
