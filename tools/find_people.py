from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.client import PeopleSearchAPIError, api_key_from, request


class FindPeopleTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        query = str(tool_parameters.get("query") or "").strip()
        if not query:
            raise PeopleSearchAPIError("query is required.")
        raw_count = tool_parameters.get("count", 5)
        try:
            count = max(1, min(25, int(raw_count)))
        except (TypeError, ValueError):
            count = 5
        with_email = bool(tool_parameters.get("with_email", True))

        data = request(
            "POST",
            "/api/v1/deliver",
            api_key_from(self.runtime.credentials),
            json={"query": query, "count": count, "withEmail": with_email},
            timeout=90.0,
        )
        yield self.create_json_message(data)
