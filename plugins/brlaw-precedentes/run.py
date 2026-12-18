"""Inicia o brlaw_mcp_server (github.com/pdmtt/brlaw_mcp_server).

Na primeira execucao, baixa o Chromium usado pelo patchright (fica em cache depois).
A saida da instalacao vai para stderr para nao interferir no protocolo MCP.
"""
import subprocess
import sys

subprocess.run(
    [sys.executable, "-m", "patchright", "install", "chromium"],
    stdout=sys.stderr,
    stderr=sys.stderr,
    check=False,
)

from brlaw_mcp_server.presentation.mcp import serve  # noqa: E402

serve()
