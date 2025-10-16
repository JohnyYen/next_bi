from next_bi.analysis.core.base import EngineBase

class PandasEngine(EngineBase):
    """
    Motor para preparar datos con Pandas.
    """

    def preprocess(self, df, config: dict):
        # Seleccionar columnas si se indica
        cols = config.get("columns", df.columns.tolist())
        df = df[cols]

        # Rellenar nulos numéricos con la media
        for col in df.select_dtypes(include=["number"]).columns:
            df[col] = df[col].fillna(df[col].mean())
        return df
