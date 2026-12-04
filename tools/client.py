from typing import Any
import httpx

BASE_URL = "https://peoplesearch.im"
DEFAULT_TIMEOUT = 60.0


class PeopleSearchAPIError(Exception):
    pass


def api_key_from(credentials: dict[str, Any]) -> str:
    key = str((credentials or {}).get("api_key") or "").strip()
    if not key:
        raise PeopleSearchAPIError("Missing PeopleSearch.im API key.")
    return key


def request(
    method: str,
    path: str,
    api_key: str,
    *,
    json: dict[str, Any] | None = None,
    timeout: float = DEFAULT_TIMEOUT,
) -> dict[str, Any]:
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "application/json",
        "User-Agent": "peoplesearch-dify-plugin/0.1.0",
    }
    if json is not None:
        headers["Content-Type"] = "application/json"

    try:
        with httpx.Client(base_url=BASE_URL, timeout=timeout) as client:
            resp = client.request(method, path, headers=headers, json=json)
    except httpx.TimeoutException:
        raise PeopleSearchAPIError("PeopleSearch.im request timed out. Try a smaller batch or retry.") from None
    except httpx.HTTPError as exc:
        raise PeopleSearchAPIError(f"Network error contacting PeopleSearch.im: {exc.__class__.__name__}") from None

    try:
        data = resp.json()
    except Exception:
        data = {}

    if resp.status_code == 401:
        raise PeopleSearchAPIError("Invalid PeopleSearch.im API key. Check your key at https://peoplesearch.im/developers.")
    if resp.status_code == 402:
        msg = data.get("error") or data.get("message") or "Insufficient PeopleSearch.im credits."
        raise PeopleSearchAPIError(f"{msg} Top up credits at https://peoplesearch.im/pricing.")
    if resp.status_code >= 400:
        msg = data.get("error") or data.get("message") or f"HTTP {resp.status_code}"
        raise PeopleSearchAPIError(f"PeopleSearch.im error ({resp.status_code}): {msg}")

    if isinstance(data, dict):
        return data
    return {"data": data}
