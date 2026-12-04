from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.client import PeopleSearchAPIError, api_key_from, request


class FindLinkedInEmailTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        url = str(tool_parameters.get("url") or "").strip()
        if not url:
            raise PeopleSearchAPIError("LinkedIn profile url is required.")

        data = request(
            "POST",
            "/api/v1/tools",
            api_key_from(self.runtime.credentials),
            json={"tool": "linkedin-email-finder", "input": {"url": url}},
            timeout=60.0,
        )
        yield self.create_json_message(data)
