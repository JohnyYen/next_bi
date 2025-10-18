from next_bi.analysis.core.base import EngineBase
from .pandas_engine import PandasEngine

class EngineFactory:

    @staticmethod
    def create(type : str, data) -> EngineBase:
        engine_strategies = {
            "pandas": PandasEngine(data)
        }

        engine = engine_strategies[type]

        if not engine:
            raise ValueError("Tipo de motor de análisis no soportado")
    
        return engine