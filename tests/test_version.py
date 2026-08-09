import graphiti_core


def test_graphiti_core_exports_version():
    assert isinstance(graphiti_core.__version__, str)
    assert graphiti_core.__version__
