from unittest.mock import MagicMock

from graphiti_core.cross_encoder.openai_reranker_client import OpenAIRerankerClient
from graphiti_core.llm_client import LLMConfig
from graphiti_core.llm_client.azure_openai_client import AzureOpenAILLMClient


def test_openai_reranker_unwraps_base_openai_client():
    wrapped_client = MagicMock()
    azure_client = AzureOpenAILLMClient(
        azure_client=wrapped_client,
        config=LLMConfig(api_key='test-key', model='gpt-4o'),
    )
    reranker = OpenAIRerankerClient(client=azure_client)

    assert reranker.client is wrapped_client
