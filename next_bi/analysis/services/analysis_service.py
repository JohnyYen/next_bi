from analysis.engines.pandas_engine import PandasEngine
from analysis.adapter.pandas_adapter import PandasAdapter
from next_bi.analysis.llm.providers.testing_provider import TestProvider

class AnalysisService:
    """
    Orquesta la carga de datos, engine, adaptador y estrategia.
    """

    def __init__(self, strategy):
        self.engine = PandasEngine()
        self.strategy = strategy
        self.llm = TestProvider()

    def run_analysis(self, df, analyze_type : str) -> dict:
        # Preprocesar con el engine
        df_clean = self.engine.preprocess(df, config)

        # Crear adaptador
        adapter = PandasAdapter(df_clean)

        # Ejecutar estrategia
        result_raw = self.strategy.run(adapter, config)

        # Generar insights
        insights = self.llm.interpret(result_raw)

        return {
            "result": result_raw,
            "insights": insights
        }
