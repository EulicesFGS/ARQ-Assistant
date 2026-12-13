FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MCP_PORT=8000 \
    MCP_WORKSPACE_ROOT=/app/workspace

WORKDIR /app

COPY src/pyproject.toml ./src/
COPY src/mcp_architect/ ./src/mcp_architect/
COPY src/architecture_diagram_modernizer/ ./src/architecture_diagram_modernizer/

RUN pip install --no-cache-dir './src[image]' \
    && mkdir -p /app/workspace

WORKDIR /app/src
EXPOSE 8000

CMD ["python", "-m", "mcp_architect.server"]
