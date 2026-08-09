from graphiti_core.driver.search_interface.search_interface import SearchInterface


def test_search_interface_allows_arbitrary_types():
    assert SearchInterface.model_config['arbitrary_types_allowed'] is True
