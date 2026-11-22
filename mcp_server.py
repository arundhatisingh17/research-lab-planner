"""Read-only MCP tools for the local demo workspace."""
from contextlib import closing

from mcp.server import MCPServer

from app import connect, initialize, propose, recommend, tasks

mcp = MCPServer("Lab Planner")

def load_task(db, task_id):
    rows = tasks(db)
    for task in rows:
        if task["id"] == task_id:
            return task, rows
    raise ValueError("Task not found.")

@mcp.tool()
def task_prerequisites(task_id: int) -> dict:
    """Read a task and the status of each prerequisite."""
    with closing(connect()) as db:
        task, rows = load_task(db, task_id)
        return {"task": task, "prerequisites": [r for r in rows if r["id"] in task["dependencies"]]}

@mcp.tool()
def task_schedule_estimate(task_id: int) -> dict:
    """Estimate a task's completion from workload, dependencies, and equipment reservations."""
    with closing(connect()) as db:
        task, rows = load_task(db, task_id)
        return propose(task, rows)

@mcp.tool()
def task_research_sources(task_id: int) -> dict:
    """Find matching papers and notes and optionally generate follow-up suggestions locally."""
    with closing(connect()) as db:
        task, _ = load_task(db, task_id)
        return recommend(db, task)

if __name__ == "__main__":
    initialize()
    mcp.run()
