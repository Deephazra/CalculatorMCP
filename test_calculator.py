
import pytest
from mcp import Client

from server import mcp


@pytest.mark.anyio
async def test_add():
    async with Client(mcp) as client:
        result = await client.call_tool(
            "add",
            {"a": 5, "b": 3}
        )

        assert result.structured_content == {"result": 8.0}


@pytest.mark.anyio
async def test_subtract():
    async with Client(mcp) as client:
        result = await client.call_tool(
            "subtract",
            {"a": 10, "b": 3}
        )

        assert result.structured_content == {"result": 7.0}


@pytest.mark.anyio
async def test_multiply():
    async with Client(mcp) as client:
        result = await client.call_tool(
            "multiply",
            {"a": 5, "b": 3}
        )

        assert result.structured_content == {"result": 15.0}


@pytest.mark.anyio
async def test_divide():
    async with Client(mcp) as client:
        result = await client.call_tool(
            "divide",
            {"a": 10, "b": 2}
        )

        assert result.structured_content == {"result": 5.0}


@pytest.mark.anyio
async def test_divide_by_zero():
    async with Client(mcp) as client:
        result = await client.call_tool(
            "divide",
            {"a": 10, "b": 0}
        )

        assert result.is_error
