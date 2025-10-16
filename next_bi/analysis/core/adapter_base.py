from abc import ABC, abstractmethod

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