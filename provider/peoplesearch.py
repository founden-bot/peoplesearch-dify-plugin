from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.client import PeopleSearchAPIError, api_key_from, request


class PeopleSearchProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            request("GET", "/api/v1/credits", api_key_from(credentials), timeout=15.0)
        except PeopleSearchAPIError as exc:
            raise ToolProviderCredentialValidationError(str(exc)) from None
        except Exception:
            raise ToolProviderCredentialValidationError(
                "Could not verify the PeopleSearch.im API key. Please try again."
            ) from None
