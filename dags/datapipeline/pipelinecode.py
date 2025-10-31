from dataclasses import dataclass
from abc import ABC , abstractmethod

import requests


@dataclass
class DataRecord:
    """
    Data record model using dataclass.
    """
    id:int
    name: str
    value: float

    def normalize(self):
        self.value = round(self.value, 2)
        return self

class DataSource(ABC):
    """
    Abstract base class for data sources.
    """
    @abstractmethod
    def load_data(self) -> list[DataRecord]:
        return "list of DataRecord Objects"


    @abstractmethod
    def source_name(self) -> str:
        return "Name of the Data Source"



#concerete implementation example
class CsvDataSource(DataSource):
    """
    Load data from a CSV file.
    """

    def load_data(self, file_name) -> list[DataRecord]:
        """
        Load data from a CSV file.
        Each line in the CSV is expected to have the format: id,name,value
        1,Sample1,10.5
        """

        records = []
        with open(file_name, 'r') as file:      # Open the CSV file
            next(file)                          # Skip header line
            for line in file:
                id, name, value = line.strip().split(',')                       # Split line into fields
                record = DataRecord(id=int(id), name=name, value=float(value))  # Create DataRecord object
                records.append(record.normalize())                              # Normalize and add to list
        return records

    def source_name(self) -> str:
        return "CSV Data Source"

class ApiDataSource(DataSource):
    """
    Load data from an API.
    """

    def load_data(self) -> list[DataRecord]:
        """
        Simulate loading data from an API.
        """
        url = "https://jsonplaceholder.typicode.com/users"
        response = requests.get(url)
        data = response.json()
        records = []
        for item in data:
            record = DataRecord(
                id = item['id'],
                name = item['name'],
                value = float(item['id']*10.5)  # Simulated value
            )
            records.append(record.normalize())

        return records

    def source_name(self) -> str:
        return "API Data Source"

class DbDataSource(DataSource):
    """
    Load data from a Database.
    """
    def load_data(self) -> list[DataRecord]:
        # connection to DB and fetch data logic
        user = "admin"
        password = "password"
        host = "localhost"
        database = "data_db"

        # generate connection string
        db_file_name  = "my_db.db"
        connection_string = f"sqlite:///{db_file_name}"
        print(f"Connecting to database with connection string: {connection_string}")

#        get data from DB logic here
        records = []
        # Dummy data for illustration
        for i in range(1, 6):
            record = DataRecord(
                id = i,
                name = f"DB_Record_{i}",
                value = float(i * 20.75)  # Simulated value
            )
            records.append(record.normalize())

        return records

    def source_name(self) -> str:
        return "Database Data Source"


if __name__ == '__main__':

    # Fetch data from CSV file

    csvdata = CsvDataSource()
    sourcename = csvdata.source_name()
    print(f"sourcename: {sourcename}")
    data_records = csvdata.load_data("./csv_file")
    print(data_records)

    for record in data_records:
        print(record.id , record.name, record.value)

    # fetch data from Database

    db_data_source = DbDataSource()
    sourcename = db_data_source.source_name()

    print(f"sourcename: {sourcename}")
    db_data_records = db_data_source.load_data()
    print(db_data_records)

