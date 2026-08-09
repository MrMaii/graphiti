from graphiti_core.graphiti import _merge_community_update_results


def test_merge_community_update_results_handles_any_node_count():
    communities, edges = _merge_community_update_results(
        [(['community-a'], ['edge-a']), (['community-b'], ['edge-b'])]
    )

    assert communities == ['community-a', 'community-b']
    assert edges == ['edge-a', 'edge-b']


def test_merge_community_update_results_handles_no_nodes():
    assert _merge_community_update_results([]) == ([], [])
