from analysis.core.strategy_interface import AnalysisStrategy
class DescriptiveAlgorithm(AnalysisStrategy):
    """
    Algoritmo descriptivo de ejemplo.
    """

    def run(self, adapter, config: dict):
        result = {
            "summary_numeric": adapter.describe(),
            "categorical_distributions": {},
            "correlation": None
        }

        if config.get("correlation", False):
            result["correlation"] = adapter.correlation()

        for col in config.get("categorical_columns", []):
            result["categorical_distributions"][col] = adapter.value_counts(col)

        return result
