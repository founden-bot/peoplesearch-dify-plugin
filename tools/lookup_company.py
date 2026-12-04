from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.client import PeopleSearchAPIError, api_key_from, request


class LookupCompanyTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        url = str(tool_parameters.get("url") or "").strip()
        if not url:
            raise PeopleSearchAPIError("LinkedIn company url is required.")

        data = request(
            "POST",
            "/api/v1/tools",
            api_key_from(self.runtime.credentials),
            json={"tool": "company-lookup", "input": {"url": url}},
            timeout=45.0,
        )
        yield self.create_json_message(data)
