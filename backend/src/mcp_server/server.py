from mcp.server import Server
from src.mcp_server.tools.add_task import add_task_tool
from src.mcp_server.tools.list_tasks import list_tasks_tool
from src.mcp_server.tools.complete_task import complete_task_tool
from src.mcp_server.tools.delete_task import delete_task_tool
from src.mcp_server.tools.update_task import update_task_tool


async def register_all_tools(server: Server):
    """Register all MCP tools with the server."""
    await add_task_tool(server)
    await list_tasks_tool(server)
    await complete_task_tool(server)
    await delete_task_tool(server)
    await update_task_tool(server)