from abc import ABC, abstractmethod

class DataLoader:
    def load(self, source: str, **kwargs):
        """Carga y devuelve los datos"""
        raise NotImplementedError

class EngineBase(ABC):
     
     @abstractmethod
     def preprocess(self, df, config: dict):
        return df

class AnalysisStrategy(ABC):
    """
        Interfaz base para analisis de dato
    """

    @abstractmethod
    def run(self, data_adapter, config: dict):
        pass


class AdapterBase(ABC):

    @abstractmethod
    def describe():
        pass

    @abstractmethod
    def correlation():
        pass

    @abstractmethod
    def value_counts():
        pass

    @abstractmethod
    def get_numeric_columns():
        pass