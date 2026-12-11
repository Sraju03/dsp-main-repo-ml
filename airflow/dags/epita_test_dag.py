
from datetime import datetime

from airflow.sdk import dag, task


@dag(
    dag_id="epita_test_dag",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
    tags=["epita", "testing"],
)
def epita_test_dag():

    @task
    def read_data():
        print("Reading data...")
        return "Data successfully received"

    @task
    def process_data(data):
        print(data)
        print("Processing completed!")

    process_data(read_data())


epita_test_dag()
