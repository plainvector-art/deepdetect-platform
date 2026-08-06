from abc import ABC, abstractmethod
from typing import Dict, Any, Optional

class BaseDetector(ABC):
    """Abstract Base Class for all AI and Forensic Detector Modules.
    
    Implements standard enterprise lifecycle methods allowing model hot-swapping:
    - initialize()
    - predict()
    - health()
    - version()
    - confidence()
    - metadata()
    - analyze() [Maintained for backward compatibility]
    """

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    async def initialize(self) -> bool:
        """Initialize detector resources, weights, or connections."""
        return True

    async def version(self) -> str:
        """Return model version tag."""
        return "1.0.0"

    async def health(self) -> Dict[str, Any]:
        """Return health status of detector."""
        return {"status": "HEALTHY", "name": self.name}

    async def confidence(self, raw_score: float) -> float:
        """Calibrate raw confidence output to [0.0, 1.0]."""
        return min(max(raw_score, 0.0), 1.0)

    async def metadata(self) -> Dict[str, Any]:
        """Return engine metadata and capabilities."""
        return {
            "name": self.name,
            "version": await self.version(),
            "type": self.__class__.__name__
        }

    async def supported_formats(self) -> list:
        """Return list of supported MIME types or extensions."""
        return ["*"]

    async def warmup(self) -> bool:
        """Pre-warm model weights into GPU/RAM."""
        return True

    async def predict(self, input_data: Any, **kwargs) -> Dict[str, Any]:
        """Execute core prediction engine logic."""
        if isinstance(input_data, str):
            return await self.analyze(input_data, **kwargs)
        return {"score": 0.0, "status": "UNKNOWN_INPUT"}

    @abstractmethod
    async def analyze(self, file_path: str, **kwargs) -> Dict[str, Any]:
        """Analyze asset file and return normalized metrics dictionary."""
        pass

