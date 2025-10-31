from abc import ABC, abstractmethod


class BaseIngestor(ABC):
    """
    Abstract base class for data ingestion frameworks.
    """
    @abstractmethod
    def __init__(self, source:str):
        self.source = source

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def fetch_data(self )-> list[dict]:
        pass

    @abstractmethod
    def close(self):
        pass