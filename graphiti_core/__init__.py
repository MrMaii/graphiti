from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version('graphiti-core')
except PackageNotFoundError:
    # Keep the source checkout useful before the package is installed.
    __version__ = '0.29.3'

from .graphiti import Graphiti

__all__ = ['Graphiti', '__version__']
