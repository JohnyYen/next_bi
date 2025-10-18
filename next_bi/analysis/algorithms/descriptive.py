from next_bi.analysis.core.base import AnalysisBase, EngineBase

class DescriptiveAnalysis(AnalysisBase):
    def __init__(self, engine : EngineBase):
        self.engine : EngineBase = engine

    def run(self):
        # return self.engine.describe()
        return {
            "message": "Todo funciona correctamente"
        }
