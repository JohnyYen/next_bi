from abc import ABC, abstractmethod

class EngineBase(ABC):
     
     @abstractmethod
     def preprocess(self, df, config: dict):
        return df

class AnalysisBase(ABC):
    """
        Interfaz base para analisis de dato
    """

    @abstractmethod
    def run(self, data_adapter, config: dict):
        pass


class AIProviderBase(ABC):
    @abstractmethod
    def interpreted(self, analysis_result: dict) -> str:
        pass