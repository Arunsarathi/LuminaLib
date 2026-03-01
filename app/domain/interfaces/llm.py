from abc import ABC, abstractmethod
from typing import Optional, Dict, Any

class ILLMProvider(ABC):
    @abstractmethod
    async def complete(
        self, 
        prompt: str, 
        system_prompt: Optional[str] = None,
        **kwargs: Any
    ) -> str:
        """Sends a prompt to the LLM and returns the response string."""
        pass
