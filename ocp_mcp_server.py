"""OCP MCP server: read-only OpenShift cluster health checks via FastMCP.

All tools shell out to the `oc` CLI using the user's existing kubeconfig.
No credentials are handled by this server.
"""

import re
import shutil
import subprocess

from fastmcp import FastMCP

mcp = FastMCP("ocp-mcp")

TIMEOUT = 60  # seconds per oc call
NS_PATTERN = re.compile(r"^[a-z0-9]([-a-z0-9]*[a-z0-9])?$")  # valid k8s namespace


def run_oc(*args: str) -> str:
    """Run an oc command and return stdout, or a readable error string."""
    if shutil.which("oc") is None:
        return "Error: 'oc' CLI not found in PATH."
    try:
        result = subprocess.run(
            ["oc", *args], capture_output=True, text=True, timeout=TIMEOUT
        )
    except subprocess.TimeoutExpired:
        return f"Error: 'oc {' '.join(args)}' timed out after {TIMEOUT}s."
    if result.returncode != 0:
        return f"Error: {result.stderr.strip() or 'oc command failed'}"
    return result.stdout.strip() or "No output."


# ---------------------------------------------------------------- tools

@mcp.tool()
def check_login() -> str:
    """Show the current OCP user and API server, or report that no session exists."""
    user = run_oc("whoami")
    if user.startswith("Error"):
        return f"Not logged in. {user}"
    server = run_oc("whoami", "--show-server")
    return f"User: {user}\nServer: {server}"


@mcp.tool()
def get_nodes() -> str:
    """List all cluster nodes with roles, status and version."""
    return run_oc("get", "nodes", "-o", "wide")


@mcp.tool()
def get_cluster_operators() -> str:
    """List cluster operators with Available, Progressing and Degraded status."""
    return run_oc("get", "co")


@mcp.tool()
def get_cluster_version() -> str:
    """Show the current OpenShift cluster version and update status."""
    return run_oc("get", "clusterversion")


@mcp.tool()
def get_pods(namespace: str) -> str:
    """List pods and their status in the given namespace."""
    if not NS_PATTERN.match(namespace) or len(namespace) > 63:
        return "Error: invalid namespace name."
    return run_oc("get", "pods", "-n", namespace, "-o", "wide")


# -------------------------------------------------------------- prompts

@mcp.prompt()
def login_status_prompt() -> str:
    """Summarise OCP login state."""
    return (
        "Check whether I am logged into OpenShift. Show the current user and "
        "API server, and say whether the session looks active."
    )


@mcp.prompt()
def pod_health_prompt(namespace: str) -> str:
    """Analyse pod health in a namespace."""
    return (
        f"Get all pods in namespace '{namespace}'. Identify any pods that are "
        "not Running or Completed and explain the likely cause of each."
    )


# ------------------------------------------------------------ resources

@mcp.resource("ocp://login-status")
def login_status_resource() -> str:
    """Current login status as context."""
    user = run_oc("whoami")
    if user.startswith("Error"):
        return "Status: NOT LOGGED IN"
    return f"Status: LOGGED IN\nUser: {user}"


@mcp.resource("ocp://cluster-overview")
def cluster_overview_resource() -> str:
    """Cluster version and node count as context."""
    version = run_oc(
        "get", "clusterversion", "version",
        "-o", "jsonpath={.status.desired.version}",
    )
    nodes = run_oc("get", "nodes", "--no-headers")
    count = "unknown" if nodes.startswith("Error") else len(nodes.splitlines())
    return f"OCP Version: {version}\nTotal Nodes: {count}"


if __name__ == "__main__":
    mcp.run()
