from abc import ABC, abstractmethod

class AnalysisStrategy(ABC):
    """
        Interfaz base para analisis de dato
    """

    @abstractmethod
    def run(self, data_adapter, config: dict):
        pass
