from typing import Optional, Any
from app.domain.interfaces.llm import ILLMProvider

class MockLLMProvider(ILLMProvider):
    async def complete(
        self, 
        prompt: str, 
        system_prompt: Optional[str] = None,
        **kwargs: Any
    ) -> str:
        if "summarize" in prompt.lower():
            return "This is a mock summary of the book content. It highlights the main themes and plot points for development purposes."
        if "sentiment" in prompt.lower():
            return "The sentiment of the reviews is generally positive, with users praising the clear writing and insightful analysis."
        return "This is a deterministic mock response from the LLM provider."
