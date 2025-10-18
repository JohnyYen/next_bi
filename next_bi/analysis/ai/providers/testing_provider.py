from next_bi.analysis.core.base import AIProviderBase

class TestProvider(AIProviderBase):
    def interpreted(self, analysis_dict: dict) -> str:
        return "Todo correcto!!!"