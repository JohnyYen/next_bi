from .descriptive import DescriptiveAnalysis

class AlgorithmFactory:
    @staticmethod
    def create(type, engine):
        algorithm_strategies = {
            "descriptive": DescriptiveAnalysis(engine) 
        }
        
        algorithm = algorithm_strategies[type]

        if not algorithm:
            raise ValueError("Tipo de análisis no soportado")

        return algorithm
