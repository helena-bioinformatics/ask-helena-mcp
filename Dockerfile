# syntax=docker/dockerfile:1

FROM ghcr.io/sparfenyuk/mcp-proxy:v0.12.0

LABEL org.opencontainers.image.title="Ask Helena MCP bridge"
LABEL org.opencontainers.image.description="Read-only stdio bridge to the public Ask Helena MCP endpoint"
LABEL org.opencontainers.image.source="https://github.com/helena-bioinformatics/ask-helena-mcp"
LABEL org.opencontainers.image.vendor="Helena Bioinformatics"

RUN addgroup -S askhelena && adduser -S -G askhelena askhelena

USER askhelena

CMD ["--transport", "streamablehttp", "--log-level", "WARNING", "https://api.helena.bio/ask/v1/mcp"]
