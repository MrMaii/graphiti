from unittest.mock import AsyncMock, MagicMock

import pytest

from graphiti_core.driver.neo4j_driver import Neo4jDriver


@pytest.mark.asyncio
async def test_execute_query_accepts_neo4j_parameters_keyword():
    driver = Neo4jDriver.__new__(Neo4jDriver)
    driver._database = 'neo4j'
    driver.client = MagicMock()
    expected = object()
    driver.client.execute_query = AsyncMock(return_value=expected)

    result = await driver.execute_query('RETURN $value', parameters_={'value': 1})

    assert result is expected
    driver.client.execute_query.assert_awaited_once_with(
        'RETURN $value', parameters_={'value': 1, 'database_': 'neo4j'}
    )
