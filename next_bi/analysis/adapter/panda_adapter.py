class PandasAdapter:
    """
    Adaptador que permite a los algoritmos trabajar de manera uniforme
    sin importar el engine.
    """

    def __init__(self, df):
        self.df = df

    def describe(self):
        return self.df.describe().to_dict()

    def correlation(self):
        return self.df.corr().to_dict()

    def value_counts(self, column):
        return self.df[column].value_counts().to_dict()

    def get_numeric_columns(self):
        return self.df.select_dtypes(include=["number"]).columns.tolist()
