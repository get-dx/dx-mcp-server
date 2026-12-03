import asyncio

import pytest
import requests
from fastmcp import Client

from dx_mcp_server.server import mcp
from dx_mcp_server.tools import snapshot_tools

ATTRIBUTE_GROUPS = [
    {
        "id": "MTAx",
        "name": "Location",
        "type": "admin_managed",
        "hidden": False,
        "position": 1,
        "privileged": False,
        "attributes": [
            {"id": "NDAx", "name": "US-East", "position": 1},
            {"id": "NDAy", "name": "Northeast", "position": 2},
        ],
    },
    {
        "id": "MTAy",
        "name": "Tenure",
        "type": "self_reported",
        "hidden": True,
        "position": None,
        "privileged": False,
        "attributes": [],
    },
]


class FakeResponse:
    status_code = 200

    def __init__(self, payload):
        self.payload = payload

    def json(self):
        return self.payload


@pytest.fixture
def web_api(monkeypatch):
    requests_made = []

    def serve(payload):
        def fake_get(url, params=None, headers=None, timeout=None):
            requests_made.append(
                {
                    "url": url,
                    "params": params,
                    "authorization": headers.get("Authorization"),
                }
            )
            return FakeResponse(payload)

        monkeypatch.setattr(requests, "get", fake_get)
        return requests_made

    monkeypatch.setattr(snapshot_tools, "DX_API_HOST", "https://api.example.test")
    monkeypatch.setattr(snapshot_tools, "WEB_API_TOKEN", "test-token")
    return serve


def call_tool(name, arguments=None):
    async def call():
        async with Client(mcp) as client:
            return (await client.call_tool(name, arguments or {})).data

    return asyncio.run(call())


def test_list_attribute_groups_returns_groups_with_their_values(web_api):
    requests_made = web_api({"ok": True, "attribute_groups": ATTRIBUTE_GROUPS})

    assert call_tool("listAttributeGroups") == {"attribute_groups": ATTRIBUTE_GROUPS}
    assert requests_made == [
        {
            "url": "https://api.example.test/attributeGroups.list",
            "params": {},
            "authorization": "Bearer test-token",
        }
    ]


def test_list_attribute_groups_returns_api_errors(web_api):
    web_api({"ok": False, "error": "not_authorized"})

    result = call_tool("listAttributeGroups")

    assert "attribute_groups" not in result
    assert "not_authorized" in result["error"]
