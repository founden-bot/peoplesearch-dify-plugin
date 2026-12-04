from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.client import PeopleSearchAPIError, api_key_from, request


class FindWorkEmailTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        firstname = str(tool_parameters.get("firstname") or "").strip()
        lastname = str(tool_parameters.get("lastname") or "").strip()
        company = str(tool_parameters.get("company_or_domain") or "").strip()
        if not firstname or not lastname or not company:
            raise PeopleSearchAPIError("firstname, lastname, and company_or_domain are required.")

        data = request(
            "POST",
            "/api/v1/tools",
            api_key_from(self.runtime.credentials),
            json={
                "tool": "work-email-finder",
                "input": {
                    "firstname": firstname,
                    "lastname": lastname,
                    "domainOrCompany": company,
                },
            },
            timeout=60.0,
        )
        yield self.create_json_message(data)
