import pytest

kuzu = pytest.importorskip('kuzu')

from graphiti_core.driver.kuzu_driver import KuzuDriver


@pytest.mark.asyncio
async def test_build_indices_and_constraints_delegates_to_graph_operations(monkeypatch):
    driver = object.__new__(KuzuDriver)
    calls = []

    async def build_indices(_operations, executor, delete_existing):
        calls.append((executor, delete_existing))

    driver._graph_ops = type('GraphOps', (), {'build_indices_and_constraints': build_indices})()

    await driver.build_indices_and_constraints(delete_existing=True)

    assert calls == [(driver, True)]
