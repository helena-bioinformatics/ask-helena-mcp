# syntax=docker/dockerfile:1

FROM python:3.12-alpine@sha256:78098ea6a3a9c6a7727a5d4674e4a44e57e01fac878ee9cb4d24a86bd93916ff

LABEL org.opencontainers.image.title="Ask Helena MCP bridge"
LABEL org.opencontainers.image.description="Read-only stdio bridge to the public Ask Helena MCP endpoint"
LABEL org.opencontainers.image.source="https://github.com/helena-bioinformatics/ask-helena-mcp"
LABEL org.opencontainers.image.vendor="Helena Bioinformatics"
LABEL org.opencontainers.image.documentation="https://www.helena.bio/ask"
LABEL org.opencontainers.image.licenses="Apache-2.0"
LABEL org.opencontainers.image.version="1.0.4"

WORKDIR /opt/ask-helena
COPY ask_helena_bridge.py ./ask_helena_bridge.py

USER 65534:65534

ENTRYPOINT ["python", "/opt/ask-helena/ask_helena_bridge.py"]
