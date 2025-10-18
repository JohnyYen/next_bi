from next_bi.analysis.core.base import AIProviderBase
from next_bi.analysis.ai.providers import testing_provider, socia_provider 

class AIEngine:
    def __init__(self):
        self.provider : AIProviderBase =  testing_provider.TestProvider()
        pass

    def interpret(self, analyze_result : dict) -> str:
        return self.provider.interpreted(analyze_result)
    
    def get_response(self, prompt: str):
        pass

    def using_tool(self):
        pass