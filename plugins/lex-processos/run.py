"""Inicia o MCP Juridico Brasil (github.com/ehrodan/lexmcp) expondo so as tools listadas no argumento."""
import asyncio
import sys

from mcp_juridico_brasil import server

manter = {n.strip() for n in sys.argv[1].split(",") if n.strip()}


async def _todas():
    return {t.name for t in await server.app.list_tools()}


server.app.disable(names=asyncio.run(_todas()) - manter)
server.main()
