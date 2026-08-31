import json
from collections.abc import Generator
from typing import Any
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from tools.mcp_client import call_tool


class SearchPublicKnowledgeTool(Tool):
    def _invoke(
        self, tool_parameters: dict[str, Any]
    ) -> Generator[ToolInvokeMessage, None, None]:
        args = {
            "question": str(tool_parameters.get("question", "")).strip(),
            "site": str(tool_parameters.get("site", "all")),
        }
        yield self.create_text_message(
            json.dumps(call_tool("search_public_knowledge", args), ensure_ascii=False)
        )
