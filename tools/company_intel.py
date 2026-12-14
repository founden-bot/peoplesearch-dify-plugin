from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.client import PeopleSearchAPIError, api_key_from, request


class CompanyIntelTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        domain = str(tool_parameters.get("domain") or "").strip()
        if not domain:
            raise PeopleSearchAPIError("domain is required.")

        data = request(
            "POST",
            "/api/v1/tools",
            api_key_from(self.runtime.credentials),
            json={"tool": "company-intel", "input": {"domain": domain}},
            timeout=45.0,
        )
        yield self.create_json_message(data)
