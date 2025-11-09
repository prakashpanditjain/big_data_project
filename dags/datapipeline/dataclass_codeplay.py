from abc import ABC
from abc import abstractmethod
from dataclasses import dataclass

import requests


@dataclass
class DataRecord:
    """
    Data record model using dataclass.
    """
    id: int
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


# concerete implementation example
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
        with open(file_name, 'r') as file:  # Open the CSV file
            next(file)  # Skip header line
            for line in file:
                id, name, value = line.strip().split(',')  # Split line into fields
                record = DataRecord(id=int(id), name=name, value=float(value))  # Create DataRecord object
                records.append(record.normalize())  # Normalize and add to list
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
                id=item['id'],
                name=item['name'],
                value=float(item['id'] * 10.5)  # Simulated value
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
        db_file_name = "my_db.db"
        connection_string = f"sqlite:///{db_file_name}"
        print(f"Connecting to database with connection string: {connection_string}")

        #        get data from DB logic here
        records = []
        # Dummy data for illustration
        for i in range(1, 6):
            record = DataRecord(
                id=i,
                name=f"DB_Record_{i}",
                value=float(i * 20.75)  # Simulated value
            )
            records.append(record.normalize())

        return records

    def source_name(self) -> str:
        return "Database Data Source"


@dataclass(order=True)
class mydataclasslogs():
    """
    Simple logging dataclass.
    """
    log_id: int
    message: str
    level: str
    locations: list[str]


# Normal class defination example
class mylogs():
    """
    simple logging class.
    """

    def __init__(self, log_id: int, message: str, level: str, locations: list[str]):
        self.log_id = log_id
        self.message = message
        self.level = level
        self.locations = locations


def main():
    # Fetch data from CSV file

    """"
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
    """

    #     dataclasses function calling -
    logs: mydataclasslogs = mydataclasslogs(log_id=2, message="Data ingestion completed", level="INFO",
                                            locations=["server1", "server2"])
    log2: mydataclasslogs = mydataclasslogs(log_id=3, message="Data Ingestion 2 completed again", level='LOG',
                                            locations=['location1.2', 'location2.2'])
    log3: mydataclasslogs = mydataclasslogs(log_id=3, message="data ingestion 2 ", level='LOG',
                                            locations=['location3.3', 'locaiton4.3'])
    print(f"difference {log2 != log3}")

    print(f"Dataclass object \t {logs}")

    # simpleclass function calling
    simpleclasslog1: mylogs = mylogs(log_id=1, message="Data ingestion completed", level="INFO",
                                     locations=["server1.0", "server1.1"])
    simpleclasslog2: mylogs = mylogs(log_id=2, message="Data ingestion completed", level="INFO",
                                     locations=["server2.1", "server2.2"])
    print(f"Simple class object \t {logs}")
    print(simpleclasslog2)

    #     sort the object in order
    log_dir: list[mydataclasslogs] = [logs, log2, log3]
    print(log_dir.sort())


if __name__ == '__main__':
    # main()
    main()
