from typing import Any

import pytest

from graphiti_core.driver.driver import GraphProvider
from graphiti_core.driver.falkordb.operations.search_ops import FalkorSearchOperations
from graphiti_core.search.search_filters import SearchFilters
from graphiti_core.search.search_utils import edge_fulltext_search


class RecordingFalkorDriver:
    provider = GraphProvider.FALKORDB
    search_interface = None
    fulltext_syntax = ''

    def __init__(self):
        self.cypher_query = ''
        self.params: dict[str, Any] = {}

    def build_fulltext_query(
        self, query: str, group_ids: list[str] | None = None, max_query_length: int = 128
    ) -> str:
        return query

    async def execute_query(self, cypher_query_: str, **kwargs: Any):
        self.cypher_query = cypher_query_
        self.params = kwargs
        return [], None, None


def assert_candidate_limit_before_match(driver: RecordingFalkorDriver):
    assert driver.params['candidate_limit'] == 40
    assert driver.cypher_query.index('LIMIT $candidate_limit') < driver.cypher_query.index(
        'MATCH (n:Entity)'
    )


@pytest.mark.asyncio
async def test_generic_falkor_edge_fulltext_limits_before_node_lookup():
    driver = RecordingFalkorDriver()

    await edge_fulltext_search(
        driver, 'api test', SearchFilters(), group_ids=['group-a'], limit=10  # type: ignore[arg-type]
    )

    assert_candidate_limit_before_match(driver)


@pytest.mark.asyncio
async def test_falkor_operations_edge_fulltext_limits_before_node_lookup():
    driver = RecordingFalkorDriver()

    await FalkorSearchOperations().edge_fulltext_search(
        driver, 'api test', SearchFilters(), group_ids=['group-a'], limit=10  # type: ignore[arg-type]
    )

    assert_candidate_limit_before_match(driver)
