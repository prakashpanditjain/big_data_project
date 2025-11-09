"""
DAG definition for a data pipeline that extracts data from CSV files, an API, and a database.

"""
from datetime import datetime

from airflow import DAG

default_args = {
    "owner": "data_engineer",
    "retries": 2,
    "schedule_interval": "@daily",
    "tags": ["data_pipeline"],
    "catchup": True,
    "start_date": datetime(2025, 1, 1),
}

dag = DAG(
    dag_id="datapipeline_dag",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    default_args=default_args,
    tags=["data_pipeline"],
)

with ((dag)):
    from airflow.operators.python import PythonOperator
    from dags.datapipeline.dataclass_codeplay import CsvDataSource, ApiDataSource, DbDataSource

    def run_csv_data_source():
        """
        Function to run CSV data source ingestion.
        """
        csvdata = CsvDataSource()
        sourcename = csvdata.source_name()
        print(f"sourcename: {sourcename}")
        data_records = csvdata.load_data("/usr/local/airflow/dags/datapipeline/csv_file")
        print(data_records)

        for record in data_records:
            print(record.id , record.name, record.value)

    def run_api_data_source():
        """
        Function to run API data source ingestion.
        """
        apidata = ApiDataSource()
        sourcename = apidata.source_name()
        print(f"sourcename: {sourcename}")

        api_data_records = apidata.load_data()
        print(api_data_records)

        for record in (api_data_records):
            print(record.id, record.name, record.value)

    def run_db_data_source():
        """
        Function to run Database data source ingestion.
        """
        db_data_source = DbDataSource()
        sourcename = db_data_source.source_name()

        print(f"sourcename: {sourcename}")
        db_data_records = db_data_source.load_data()
        print(db_data_records)

    csv_task = PythonOperator(
        task_id="run_csv_data_source",
        python_callable=run_csv_data_source
    )

    api_task = PythonOperator(
        task_id="run_api_data_source",
        python_callable=run_api_data_source
    )

    db_task = PythonOperator(
        task_id="run_db_data_source",
        python_callable=run_db_data_source
    )

    csv_task >>    api_task >>    db_task