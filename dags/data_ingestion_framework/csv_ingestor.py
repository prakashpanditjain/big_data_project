from dags.data_ingestion_framework.base import BaseIngestor


class CSVIngestor(BaseIngestor):
    """
    Concrete implementation of BaseIngestor for CSV files.
    """

    def __init__(self):
        super().__init__(source="csv")

    def connect(self):
        print("Connecting to CSV data source.")

    def fetch_data(self) -> list[dict]:
        print("Fetching data from CSV file.")
        # Dummy implementation, replace with actual CSV reading logic
        return [{"column1": "value1", "column2": "value2"}]

    def close(self):
        print("Closing connection to CSV data source.")
